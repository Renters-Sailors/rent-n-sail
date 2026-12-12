from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class ApiModel(BaseModel):
    """JSON uses camelCase while Python keeps snake_case names."""

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)
