from typing import TYPE_CHECKING
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from model.base import Base

if TYPE_CHECKING:
    from model.usuario import Usuario
    from model.banda import Banda

class Instrumento(Base):
    __tablename__ = "instrumento"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), nullable= False, unique=True)
    usuarios: Mapped[list["Usuario"]] = relationship(secondary="usuario_instrumento", back_populates="instrumentos")
    bandas: Mapped[list["Banda"]] = relationship(secondary="banda_instrumento", back_populates="instrumentos")