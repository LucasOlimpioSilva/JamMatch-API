from sqlalchemy import Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from model.base import Base

class UsuarioInstrumento(Base):
    __tablename__ = "usuario_instrumento"

    usuario_id: Mapped[int] = mapped_column(Integer, ForeignKey("usuario.id"), primary_key=True)
    instrumento_id: Mapped[int] = mapped_column(Integer, ForeignKey("instrumento.id"), primary_key=True)