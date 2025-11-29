from fastapi import APIRouter, Body, status, HTTPException, Query
from uuid import UUID, uuid4
from models.categoria import CategoriaModel
from contrib.dependencies import DatabaseDependency
from sqlalchemy.exc import SQLAlchemyError, NoResultFound
from schema import CategoriaIn, CategoriaOut
from sqlalchemy.future import select

router = APIRouter()

@router.post(
        '/', 
        summary='Criar uma nova categoria', 
        status_code= status.HTTP_201_CREATED,
        response_model= CategoriaOut
        )
async def post(
    db_session: DatabaseDependency, 
    categoria_in: CategoriaIn = Body(...)
    ) -> CategoriaOut:

    categoria_out = CategoriaOut(id=uuid4(), **categoria_in.model_dump())
    categoria_model = CategoriaModel(**categoria_out.model_dump())
    
    db_session.add(categoria_model)
    await db_session.commit()
    return categoria_out


@router.get(
    '/',
    summary="Consultar todas as Categorias",
    status_code=status.HTTP_200_OK,
    
    
)
async def query(
    db_session: DatabaseDependency,
    offset: int = Query(0, ge=0, description="Quantidade a pular (>=0)"),
    limit: int = Query(10, ge=1, le=1000, description="Quantidade a retornar (1-1000)")
    ):
    categorias:list[CategoriaOut] = (await db_session.execute(select(CategoriaModel))).scalars().all() # type: ignore
    
    return {
        "total": len(categorias),
        "skip": offset,
        "limit": limit,
        "items": categorias[offset: offset + limit]
    }

@router.get(
    '/{id}',
    summary="Consultar Categoria por Id",
    status_code=status.HTTP_200_OK,
    response_model=CategoriaOut,
)
async def query_id(id: str, db_session: DatabaseDependency) -> CategoriaOut:
    
    try:
        uuid_obj = UUID(id)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"ID {id} inválido: o formato deve ser um UUID válido."
        )

    categoria = (
        await db_session.execute(
            select(CategoriaModel).filter_by(id=uuid_obj)
        )
    ).scalars().first()

    if categoria is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Categoria não encontrada no id: {uuid_obj}'
        )
        
    
    return CategoriaOut.model_validate(categoria)

             
    
        