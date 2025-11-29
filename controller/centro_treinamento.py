from fastapi import APIRouter, HTTPException, Query, status, Body 
from schema.centro_treinamento import CentroTreinamentoIn, CentroTreinamentoOut
from models.centro_treinamento import CentroTreinamentoModel
from contrib.dependencies import DatabaseDependency
from sqlalchemy.future import select
from uuid import uuid4, UUID


router = APIRouter()

@router.post(
    '/',
    summary='Criar um novo Centro de Treinamento',
    status_code=status.HTTP_201_CREATED,
    response_model=CentroTreinamentoOut
)
async def post(
    db_session: DatabaseDependency,
    centro_treinamento_in: CentroTreinamentoIn = Body(...)
) -> CentroTreinamentoOut:
    centro_treinamento_out = CentroTreinamentoOut(id=uuid4(), **centro_treinamento_in.model_dump())
    centro_treinamento_model = CentroTreinamentoModel(**centro_treinamento_out.model_dump())
    
    db_session.add(centro_treinamento_model)
    await db_session.commit()
    return centro_treinamento_out

@router.get(
    '/',
    summary='Consultar todos os Centros de Treinamento',
    status_code=status.HTTP_200_OK,
    
)
async def query(
    db_session: DatabaseDependency,
    offset: int = Query(0, ge=0, description="Quantidade a pular (>=0)"),
    limit: int = Query(10, ge=1, le=1000, description="Quantidade a retornar (1-1000)"),
    ):
    centros_treinamento:list[CentroTreinamentoOut] = (
        await db_session.execute(select(CentroTreinamentoModel))
        ).scalars().all() # type: ignore
    
    return {
        "total": len(centros_treinamento),
        "skip": offset,
        "limit": limit,
        "items": centros_treinamento[offset: offset + limit]
    }

@router.get(
    '/{id}',
    summary="Consultar Centro de Treinamento por Id",
    status_code=status.HTTP_200_OK,
    response_model=CentroTreinamentoOut,
)
async def query_id(id: str, db_session: DatabaseDependency) -> CentroTreinamentoOut:
    
    try:
        uuid_obj = UUID(id)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"ID {id} inválido: o formato deve ser um UUID válido."
        )

    centro_treinamento = (
        await db_session.execute(
            select(CentroTreinamentoModel).where(CentroTreinamentoModel.id == uuid_obj)
        )
    ).scalars().first()

    if centro_treinamento is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Categoria não encontrada no id: {uuid_obj}'
        )
        
    
    return CentroTreinamentoOut.model_validate(centro_treinamento)

@router.get(
    '/{name}',
    summary="Consultar Centro de Treinamento por Id",
    status_code=status.HTTP_200_OK,
    response_model=CentroTreinamentoOut,
)
async def query_name(name: str, db_session: DatabaseDependency) -> CentroTreinamentoOut:
    
    centro_treinamento = (
        await db_session.execute(
            select(CentroTreinamentoModel).where(CentroTreinamentoModel.nome == name)
        )
    ).scalars().first()

    if centro_treinamento is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Centro de Treinamento não encontrado com nome: {name}'
        )
        
    
    return CentroTreinamentoOut.model_validate(centro_treinamento)