from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from db import db


class CategoriaModel(db.Model):
    __tablename__ = "categorias"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80), unique=True)
