from fastapi import APIRouter, Body, HTTPException, Query, status
from sqlalchemy import and_
from contrib.dependencies import DatabaseDependency
from sqlalchemy.future import select
from schema import AtletaIn, AtletaOut, AtletaUpdate, CategoriaOut, CentroTreinamentoOut
from models.atleta import AtletaModel
from models.categoria import CategoriaModel
from models.centro_treinamento import CentroTreinamentoModel
from uuid import UUID, uuid4
from datetime import datetime, timezone

router = APIRouter()

def get_nome(list_info, id_info):
    return next((c.nome for c in list_info if c.id == id_info), None)


@router.post(
    '/',
    summary='Criar um novo Atleta',
    status_code=status.HTTP_201_CREATED,
    response_model=AtletaOut
)
async def post(
    db_session: DatabaseDependency,
    atleta_in: AtletaIn = Body(...)
) -> AtletaOut:
    
    categoria_id = atleta_in.categorias_id
    centros_treinamento_id = atleta_in.centros_treinamento_id
    cpf_novo = atleta_in.cpf 

    cpf_existente = (
        await db_session.execute(
            select(AtletaModel).filter_by(cpf= cpf_novo)
        )
    ).scalars().first()

    if cpf_existente:
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f'Já existe um atleta cadastrado com o cpf: {cpf_novo}'
        )

    categoria = (
        await db_session.execute(
            select(CategoriaModel).filter_by(id=categoria_id)
        )
    ).scalars().first()

    centro_treinamento = (
        await db_session.execute(
            select(CentroTreinamentoModel).filter_by(id=centros_treinamento_id)
        )
    ).scalars().first()

    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'Categoria não encontrada no id {categoria_id}'
        )
    if not centro_treinamento:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'Centro de Treinamento não encontrada no id {centros_treinamento_id}'
        )
    try:
        #atleta_out = AtletaOut(id=uuid4(), creation_date=datetime.now(timezone.utc), **atleta_in.model_dump())
        atleta_out = AtletaOut(id=uuid4(), creation_date=datetime.now(), **atleta_in.model_dump())
        atleta_model = AtletaModel(**atleta_out.model_dump())

        # Se caso a gente passar o nome na requisicao
        #atleta_model = AtletaOut(**atleta_out.model_dump(exclude={'categoria'}))
        #atleta_model.categoria_id = categoria.id
        
        db_session.add(atleta_model)
        await db_session.commit()
    except Exception:
        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail='Ocorreu um erro ao inserir os dados no banco'
        )

    return atleta_out

@router.get(
    '/',
    summary="Consultar todos os atletas",
    status_code=status.HTTP_200_OK,
    
)
async def query(
    db_session: DatabaseDependency,
    offset: int = Query(0, ge=0, description="Quantidade a pular (>=0)"),
    limit: int = Query(10, ge=1, le=1000, description="Quantidade a retornar (1-1000)"),
    ):
    atletas:list[AtletaOut] = (await db_session.execute(select(AtletaModel))).scalars().all() # type: ignore
    categorias:list[CategoriaOut] = (await db_session.execute(select(CategoriaModel))).scalars().all() # type: ignore
    centros_treinamento:list[CentroTreinamentoOut] = (await db_session.execute(select(CentroTreinamentoModel))).scalars().all() # type: ignore
    
    novos_atletas = []

    for atleta in atletas:
        novos_atletas.append({
            "nome": atleta.nome,
            "categoria" : get_nome(categorias, atleta.categorias_id),
            "centro_treinamento" : get_nome(centros_treinamento, atleta.centros_treinamento_id)

        })
        


    return {
        "total": len(novos_atletas),
        "offset": offset,
        "limit": limit,
        "items": novos_atletas[offset: offset + limit]
    }

@router.get(
    '/{id}',
    summary="Consultar Atleta por Id",
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut,
)
async def query_id(id: str, db_session: DatabaseDependency) -> AtletaOut:
    
    try:
        uuid_obj = UUID(id)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"ID {id} inválido: o formato deve ser um UUID válido."
        )

    atleta: AtletaOut = (
        await db_session.execute(
            #select(AtletaModel).where(AtletaModel.id == uuid_obj)
            select(AtletaModel).filter_by(id=uuid_obj)
        )
    ).scalars().first() # type: ignore
    
    if atleta is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Atleta não encontrado no id: {uuid_obj}'
        )
            
    return AtletaOut.model_validate(atleta)

@router.get(
    '/',
    summary="Consultar Atleta por Nome e CPF",
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut,
)
async def query_name_cpf(name: str, cpf: str,  db_session: DatabaseDependency) -> AtletaOut:
    
    atleta: AtletaOut = (
        await db_session.execute(
            #select(AtletaModel).where(AtletaModel.id == uuid_obj)
            select(AtletaModel).filter(
                and_(
                    AtletaModel.nome == name,
                    AtletaModel.cpf == cpf
                )
            )
        )
    ).scalars().first() # type: ignore
    
    if atleta is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Atleta não encontrado com nome: {name}'
        )
            
    return AtletaOut.model_validate(atleta)

@router.patch(
    '/id',
    summary='Editar um atleta pelo id',
    status_code=status.HTTP_200_OK,
    response_model=AtletaOut
)
async def get(id: str, db_session: DatabaseDependency, atleta_up: AtletaUpdate= Body(...)) ->  AtletaOut:
    
    try:
        uuid_obj = UUID(id)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"ID {id} inválido: o formato deve ser um UUID válido."
        )
    
    atleta: AtletaOut = (
        await db_session.execute(select(AtletaModel).filter_by(id=uuid_obj))
    ).scalars().first() # type: ignore

    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Atleta não encontrado no id: {uuid_obj}'
        )
    
    atleta_update = atleta_up.model_dump(exclude_unset=True)
    for key, value in atleta_update.items():
        setattr(atleta, key, value)
    
    await db_session.commit()
    await db_session.refresh(atleta)
    return atleta

@router.delete(
    '/{id}',
    summary="Apagar Atleta por Id",
    status_code=status.HTTP_204_NO_CONTENT,
    
)
async def delete_id(id: str, db_session: DatabaseDependency) -> None:
    
    try:
        uuid_obj = UUID(id)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"ID {id} inválido: o formato deve ser um UUID válido."
        )

    atleta: AtletaOut = (
        await db_session.execute(select(AtletaModel).filter_by(id=uuid_obj))
    ).scalars().first() # type: ignore

    await db_session.delete(atleta)
    await db_session.commit()
        
            
   