import datetime
from decimal import Decimal
from typing import Self

from pydantic import ConfigDict, Field, model_validator

from api_model import ApiModel
from clock import ClockTime
from models import RentalDuration
from opening_hours.schedule import OPENING_HOURS_BY_WEEKDAY


class ReservationCreate(ApiModel):
    equipment_id: int
    duration: RentalDuration
    date: datetime.date
    start_time: ClockTime | None = None
    # ge -> Greater or equal | le -> Less or equal
    quantity: int = Field(ge=1, le=10)

    @model_validator(mode="after")
    def check_booking(self) -> Self:
        if self.date < datetime.date.today():
            raise ValueError("The reservation date must not be in the past")

        if (hours := OPENING_HOURS_BY_WEEKDAY.get(self.date.isoweekday())) is None:
            raise ValueError("The rental is closed on that day")

        if self.duration is RentalDuration.full_day:
            if self.start_time is not None:
                raise ValueError("A full-day booking must not have a start_time")
            return self

        if self.start_time is None:
            raise ValueError("start_time is required unless the duration is full-day")

        duration_hours = 1 if self.duration is RentalDuration.hour else 2
        start = datetime.datetime.combine(self.date, self.start_time)
        end = start + datetime.timedelta(hours=duration_hours)
        closes = datetime.datetime.combine(self.date, hours.closes)

        if not (hours.opens <= self.start_time and end <= closes):
            raise ValueError(
                f"start_time must be between {hours.opens:%H:%M} and "
                f"{hours.closes:%H:%M} and finish by closing"
            )

        return self


class ReservationResponse(ApiModel):
    id: int
    equipment_id: int
    duration: RentalDuration
    date: datetime.date
    start_time: ClockTime | None = None
    quantity: int
    total: Decimal

    model_config = ConfigDict(from_attributes=True)
