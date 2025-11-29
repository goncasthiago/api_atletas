from datetime import datetime
from sqlalchemy import Integer, Float, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from contrib.models import BaseModel
from .atleta import AtletaModel


class CategoriaModel(BaseModel):
    __tablename__ = 'categorias'
    nome: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)
    atletas: Mapped[list["AtletaModel"]] = relationship(back_populates="categorias") # type: ignore

AtletaModel.categorias = relationship("CategoriaModel", back_populates="atletas")