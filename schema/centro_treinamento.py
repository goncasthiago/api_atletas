from typing import Annotated
from pydantic import Field, UUID4, ConfigDict
from contrib.schemas import BaseSchema

class CentroTreinamento(BaseSchema):
    nome: Annotated[str, Field(description='Nome do Centro de Treinamento', examples=['CT de Santo andre'] ,max_length=20 )]
    endereco: Annotated[str, Field(description='Endereço do Centro de Treinamento', examples=['Av Onze de junho, 799'] ,max_length=60 )]
    proprietario: Annotated[str, Field(description='Proprietario do Centro de Treinamento', examples=['Thiago Debia'] ,max_length=30 )]

class CentroTreinamentoIn(CentroTreinamento):
    pass

class CentroTreinamentoOut(CentroTreinamento):
    id: Annotated[UUID4, Field(description= 'Identificador do Centro de Treinamento')]
    model_config = ConfigDict(from_attributes=True)