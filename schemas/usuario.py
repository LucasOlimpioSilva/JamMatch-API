from datetime import datetime
from pydantic import BaseModel, ConfigDict
from pydantic import RootModel

class UsuarioSchema(BaseModel):
    nome: str
    email: str
    senha: str
    biografia: str | None = None
    cidade: str | None = None
    estado: str | None = None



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
    id:int


class UsuarioQuery(BaseModel):
    nome: str | None = None

    
class UsuarioListResponseSchema(RootModel[list[UsuarioResponseSchema]]):
    pass