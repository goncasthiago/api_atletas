from fastapi import APIRouter
from controller import atleta, categoria, centro_treinamento

api_router = APIRouter()

api_router.include_router(atleta, prefix='/atletas', tags=['atletas'])
api_router.include_router(categoria, prefix='/categorias', tags=['categoria'])
api_router.include_router(centro_treinamento, prefix='/centro-treinemanto', tags=['centro-treinamento'])
