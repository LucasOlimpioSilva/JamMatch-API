from pydantic import BaseModel, RootModel, ConfigDict, Field


class InstrumentoResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nome: str

class InstrumentoQuery(BaseModel):
    nome: str | None = Field(default=None, min_length=1, max_length=100)

class InstrumentoPath(BaseModel):
    id: int = Field(gt=0)

class InstrumentoListResponseSchema(RootModel[list[InstrumentoResponseSchema]]):
    pass


