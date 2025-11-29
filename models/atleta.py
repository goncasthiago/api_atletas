from datetime import datetime
from sqlalchemy import ForeignKey, Integer, Float, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from contrib.models import BaseModel

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .categoria import CategoriaModel
    from .centro_treinamento import CentroTreinamentoModel


class AtletaModel(BaseModel):
    __tablename__ = 'atletas'
    nome: Mapped[str] = mapped_column(String(50), nullable=False)
    cpf: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    idade: Mapped[int] = mapped_column(Integer, nullable=False)
    peso: Mapped[float] = mapped_column(Float, nullable=False)
    altura: Mapped[float] = mapped_column(Float, nullable=False)
    sexo: Mapped[str] = mapped_column(String(1), nullable=False)
    creation_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    categorias_id : Mapped[PG_UUID] = mapped_column(ForeignKey('categorias.id'))
    centros_treinamento_id : Mapped[PG_UUID] = mapped_column(ForeignKey('centros_treinamento.id'))
    #categorias: Mapped["CategoriaModel"] = relationship(back_populates="atletas") # type: ignore
    #centros_treinamento: Mapped["CentroTreinamentoModel"] = relationship(back_populates="atletas") # type: ignore
   