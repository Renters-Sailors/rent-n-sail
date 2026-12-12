import decimal

from pydantic import ConfigDict

from api_model import ApiModel


class Capacity(ApiModel):
    model_config = ConfigDict(from_attributes=True)

    min: int
    max: int


class Prices(ApiModel):
    model_config = ConfigDict(from_attributes=True)

    hour: decimal.Decimal
    two_hours: decimal.Decimal
    full_day: decimal.Decimal


class RentalEquipmentResponse(ApiModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str
    capacity: Capacity
    prices: Prices
    slug: str
    width: int
    height: int


class EquipmentNotFound(ApiModel):
    detail: str = "Equipment not found"
