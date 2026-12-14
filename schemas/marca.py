from pydantic import BaseModel, ConfigDict, Field


class MarcaCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    nombre: str = Field(min_length=1, max_length=80)


class MarcaResponse(MarcaCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
