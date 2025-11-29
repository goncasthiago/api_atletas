from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    # Conexao local - Servidor Postgresql no Docker
    DB_URL: str = Field(default='postgresql+asyncpg://atleta:atleta@localhost/atleta') 

settings = Settings()