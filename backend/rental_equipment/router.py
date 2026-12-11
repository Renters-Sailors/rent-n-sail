from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from database import AsyncDbSession
from models import RentalEquipment
from rental_equipment.schemas import RentalEquipmentResponse

router = APIRouter(prefix="/rental_equipment")


@router.get("/{equipment_id}")
async def get_equipment_by_id(
    equipment_id: int, session: AsyncDbSession
) -> RentalEquipmentResponse:
    """Get an equipment by id, or 404 when there is none."""
    equipment = await session.get(RentalEquipment, equipment_id)
    if equipment is None:
        raise HTTPException(404, "Rental equipment not found.")
    return RentalEquipmentResponse.model_validate(equipment)


@router.get("")
async def get_all_equipment(session: AsyncDbSession) -> list[RentalEquipmentResponse]:
    result = await session.execute(select(RentalEquipment).order_by(RentalEquipment.id))
    equipment_sequence = result.scalars().all()
    return [RentalEquipmentResponse.model_validate(item) for item in equipment_sequence]
