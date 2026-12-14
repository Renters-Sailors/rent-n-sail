import datetime
from typing import Annotated

from authtuna.core.database import User
from authtuna.integrations.fastapi_integration import get_current_user
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select

from database import AsyncDbSession
from models import RentalDuration, RentalEquipment, Reservation
from reservation.cancellation import CANCELLATION_CUTOFF_DAYS
from reservation.schemas import ReservationCreate, ReservationResponse

router = APIRouter(prefix="/reservations", tags=["reservations"])

CurrentUser = Annotated[User, Depends(get_current_user)]


@router.get("")
async def get_all_reservations(
    user: CurrentUser,
    session: AsyncDbSession,
) -> list[ReservationResponse]:
    result = await session.execute(
        select(Reservation)
        .where(Reservation.user_id == user.id)
        .order_by(Reservation.id.desc())
    )
    reservations = result.scalars().all()
    return [ReservationResponse.model_validate(item) for item in reservations]


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_reservation(
    payload: ReservationCreate,
    user: CurrentUser,
    session: AsyncDbSession,
) -> ReservationResponse:
    equipment = await session.get(RentalEquipment, payload.equipment_id)
    if equipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Equipment not found",
        )

    price_by_duration = {
        RentalDuration.hour: equipment.prices.hour,
        RentalDuration.two_hours: equipment.prices.two_hours,
        RentalDuration.full_day: equipment.prices.full_day,
    }
    price = price_by_duration[payload.duration]
    reservation = Reservation(
        **payload.model_dump(),
        user_id=user.id,
        total=price * payload.quantity,
    )

    session.add(reservation)
    await session.commit()
    await session.refresh(reservation)

    return ReservationResponse.model_validate(reservation)


@router.delete("/{reservation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def cancel_reservation(
    reservation_id: int,
    user: CurrentUser,
    session: AsyncDbSession,
) -> None:
    result = await session.execute(
        select(Reservation).where(
            Reservation.id == reservation_id,
            Reservation.user_id == user.id,
        )
    )
    reservation = result.scalars().first()

    if reservation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reservation not found",
        )

    if reservation.date < datetime.date.today() + datetime.timedelta(
        days=CANCELLATION_CUTOFF_DAYS
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                "Reservations cannot be cancelled less than "
                f"{CANCELLATION_CUTOFF_DAYS} day(s) before the reservation day"
            ),
        )

    await session.delete(reservation)
    await session.commit()
