from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

# Importando os elementos definidos no modelo
from model.base import Base
from model.usuario import Usuario
from model.banda import Banda
from model.instrumento import Instrumento
from model.usuario_instrumento import UsuarioInstrumento
from model.banda_instrumento import BandaInstrumento

# Diretório onde o banco será armazenado
db_path = "database/"

# Cria o diretório caso ele não exista
if not os.path.exists(db_path):
    os.makedirs(db_path)

# URL de acesso ao banco SQLite
db_url = f"sqlite:///{db_path}jammatch.db"

# Cria a engine de conexão com o banco
engine = create_engine(db_url, echo=False)

# Cria um gerenciador de sessões
Session = sessionmaker(bind=engine)

# Cria as tabelas caso ainda não existam
Base.metadata.create_all(bind=engine)