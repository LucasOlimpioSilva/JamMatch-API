from model import Session, Usuario, Banda, Instrumento
from model.usuario_instrumento import UsuarioInstrumento
from model.banda_instrumento import BandaInstrumento

session = Session()

try:
    session.query(UsuarioInstrumento).delete()
    session.query(BandaInstrumento).delete()

    session.query(Banda).delete()
    session.query(Usuario).delete()
    session.query(Instrumento).delete()

    session.commit()
    print("Registros removidos com sucesso!")

except Exception as erro:
    session.rollback()
    print(f"Erro ao limpar banco: {erro}")

finally:
    session.close()