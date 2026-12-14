from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class ProductoCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    nombre: str = Field(min_length=1, max_length=120)
    descripcion: str = Field(min_length=1)
    precio: Decimal = Field(ge=0, max_digits=10, decimal_places=2)
    stock: int = Field(strict=True, ge=0, le=2147483647)
    categoria_id: int = Field(strict=True, gt=0, le=2147483647)
    marca_id: int = Field(strict=True, gt=0, le=2147483647)


class ProductoResponse(ProductoCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    imagen_url: str | None
