from http import HTTPStatus

from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from database import AsyncDbSession
from models import RentalEquipment
from rental_equipment.schemas import (
    EquipmentNotFound,
    RentalEquipmentResponse,
)

router = APIRouter(prefix="/rental_equipment")

equipment_by_id_error_responses: dict[int | str, dict[str, type[EquipmentNotFound]]] = {
    HTTPStatus.NOT_FOUND: {"model": EquipmentNotFound},
}


@router.get("/{equipment_id}", responses=equipment_by_id_error_responses)
async def get_equipment_by_id(
    equipment_id: int, session: AsyncDbSession
) -> RentalEquipmentResponse:
    """Get an equipment by id."""
    equipment = await session.get(RentalEquipment, equipment_id)
    if not equipment:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail=EquipmentNotFound().detail,
        )

    return RentalEquipmentResponse.model_validate(equipment)


@router.get("")
async def get_all_equipment(session: AsyncDbSession) -> list[RentalEquipmentResponse]:
    result = await session.execute(select(RentalEquipment).order_by(RentalEquipment.id))
    equipment_sequence = result.scalars().all()
    return [RentalEquipmentResponse.model_validate(item) for item in equipment_sequence]
