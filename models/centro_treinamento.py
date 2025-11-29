from datetime import datetime
from sqlalchemy import Integer, Float, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from contrib.models import BaseModel
from .atleta import AtletaModel


class CentroTreinamentoModel(BaseModel):
    __tablename__ = 'centros_treinamento'
    nome: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    proprietario: Mapped[str] = mapped_column(String(60), nullable=False)
    endereco: Mapped[str] = mapped_column(String(30), nullable=False)
    atletas: Mapped[list["AtletaModel"]] = relationship(back_populates="centros_treinamento") # type: ignore

AtletaModel.centros_treinamento = relationship("CentroTreinamentoModel", back_populates="atletas")
