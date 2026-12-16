from datetime import datetime
from pydantic import BaseModel, ConfigDict, RootModel, Field


class UsuarioSchema(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    email: str  = Field(min_length=5, max_length=150)
    senha: str = Field(min_length=8, max_length=255)
    biografia: str | None = Field(default=None, max_length=500)
    cidade: str | None = Field(default=None, max_length=100)
    estado: str | None = Field(default=None,min_length=2, max_length=2)



class UsuarioResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nome: str
    email: str
    biografia: str | None = None
    cidade: str | None = None
    estado: str | None = None
    data_cadastro: datetime


class UsuarioPath(BaseModel):
    id:int = Field(gt=0)


class UsuarioQuery(BaseModel):
    nome: str | None = Field(default=None, min_length=1, max_length=100)

    
class UsuarioListResponseSchema(RootModel[list[UsuarioResponseSchema]]):
    pass