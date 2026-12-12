from fastapi import APIRouter

from opening_hours.schedule import OPENING_HOURS, OpeningHours

router = APIRouter(prefix="/opening-hours")


@router.get("")
def read_opening_hours() -> list[OpeningHours]:
    return OPENING_HOURS
