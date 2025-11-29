from typing import Annotated, Optional
from pydantic import ConfigDict, Field, PositiveFloat, UUID4
from contrib.schemas import BaseSchema,OutMixin

class Atleta(BaseSchema):
    nome: Annotated[str, Field(description='Nome do Atleta', examples=['Joao'] ,max_length=50 )]
    cpf: Annotated[str, Field(description='CPF do Atleta', examples=['123456789-12'] ,max_length=12 )]
    idade: Annotated[int, Field(description='Idade do Atleta', examples=[25])]
    peso: Annotated[PositiveFloat, Field(description='Peso do Atleta', examples=[75.50])]
    altura: Annotated[PositiveFloat, Field(description='Altura do Atleta', examples=[1.85])]
    sexo: Annotated[str, Field(description='Sexo do Atleta', examples=['M','F'],max_length=1)]
    centros_treinamento_id: Annotated[UUID4, Field(description='id do Centro de Treinamento', examples=['89afe3de-89a7-43c4-99f9-8339638c4cd2'])]
    categorias_id: Annotated[UUID4, Field(description='id da Categoria', examples=['4730805e-9cd4-462e-9067-fe6068fc32c6'])]

    model_config = ConfigDict(from_attributes=True)
    
class AtletaIn(Atleta):
    pass 

class AtletaOut(Atleta, OutMixin):
    pass

class AtletaUpdate(BaseSchema):
    nome: Annotated[Optional[str], Field(None, description='Nome do Atleta', examples=['Joao'] ,max_length=50 )]
    idade: Annotated[Optional[int], Field(None, description='Idade do Atleta', examples=[25])]