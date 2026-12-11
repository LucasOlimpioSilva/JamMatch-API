from sqlalchemy import Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from model.base import Base

class BandaInstrumento(Base):
    __tablename__= "banda_instrumento"

    banda_id: Mapped[int] = mapped_column(Integer, ForeignKey("banda.id"), primary_key=True)
    instrumento_id: Mapped[int] = mapped_column(Integer, ForeignKey("instrumento.id"), primary_key=True)