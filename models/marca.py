from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from db import db


class MarcaModel(db.Model):
    __tablename__ = "marcas"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80), unique=True)
