import datetime
from typing import TYPE_CHECKING
from sqlalchemy import String, DateTime, Text, Integer, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from model.base import Base
from model.usuario import Usuario

if TYPE_CHECKING:
    from model.instrumento import Instrumento

class Banda(Base):
    __tablename__ = "banda"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    descricao: Mapped[str | None] = mapped_column(Text)
    cidade: Mapped[str] = mapped_column(String(100), nullable=False)
    estado: Mapped[str] = mapped_column(String(2), nullable=False)
    data_criacao: Mapped[datetime.datetime] = mapped_column(DateTime, nullable=False, server_default=func.current_timestamp())
    usuario_id: Mapped[int] = mapped_column(Integer, ForeignKey("usuario.id"), nullable=False)
    criador: Mapped["Usuario"] = relationship("Usuario")
    instrumentos: Mapped[list["Instrumento"]] = relationship(secondary="banda_instrumento", back_populates="bandas")