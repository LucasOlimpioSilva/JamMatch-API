import datetime
from pydantic import BaseModel, ConfigDict, Field, RootModel
from typing import Annotated
from schemas.instrumento import InstrumentoResponseSchema

class BandaSchema(BaseModel):
    usuario_id: int = Field(gt=0)
    nome: str = Field(min_length=1, max_length=100)
    descricao: str | None = Field(default=None, max_length=500)
    cidade: str = Field(min_length=1, max_length=100)
    estado: str = Field(min_length=2, max_length=2)
    instrumentos: list[Annotated[int, Field(gt=0)]] = Field(default_factory=list)

class BandaResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nome: str
    descricao: str | None = None
    cidade: str
    estado: str
    data_criacao: datetime.datetime
    usuario_id: int
    instrumentos: list[InstrumentoResponseSchema]

class BandaPath(BaseModel):
    id:int = Field(gt=0)

class BandaQuery(BaseModel):
    nome: str | None = Field(default=None, min_length=1, max_length=100)
    instrumento_id: int | None = Field(default=None, gt=0)

class BandaListResponseSchema(RootModel[list[BandaResponseSchema]]):
    pass

