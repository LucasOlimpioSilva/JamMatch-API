import datetime
from pydantic import BaseModel, ConfigDict, Field, RootModel

class BandaSchema(BaseModel):
    usuario_id: int 
    nome: str = Field(min_length=1, max_length=100)
    descricao: str | None = Field(default=None, max_length=500)
    cidade: str = Field(min_length=1, max_length=100)
    estado: str = Field(min_length=2, max_length=2)
    instrumentos: list[int] = Field(default_factory=list)

class BandaResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nome: str
    descricao: str | None = None
    cidade: str
    estado: str
    data_criacao: datetime.datetime
    usuario_id: int
    instrumentos: list[int]

class BandaPath(BaseModel):
    id:int

class BandaQuery(BaseModel):
    nome: str | None = None

class BandaListResponseSchema(RootModel[list[BandaResponseSchema]]):
    pass

