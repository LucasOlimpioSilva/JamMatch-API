from pydantic import BaseModel, RootModel, ConfigDict


class InstrumentoResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nome: str

class InstrumentoQuery(BaseModel):
    nome: str | None = None

class InstrumentoPath(BaseModel):
    id: int

class InstrumentoListResponseSchema(RootModel[list[InstrumentoResponseSchema]]):
    pass


