from model import Session, Usuario, Instrumento

session = Session()

usuario1 = Usuario(
    nome = "Lucas",
    email = "Lucass@email.com",
    senha = "1234"
)

instrumento1 = Instrumento(
    nome = "Guitarra"
)

session.add(usuario1)
session.add(instrumento1)

usuario1.instrumentos.append(instrumento1)

session.commit()

usuario_consultado = session.query(Usuario).first()
instrumento_consultado = session.query(Instrumento).first()

for instrumento in usuario_consultado.instrumentos:
    print(instrumento.nome)

for usuario in instrumento_consultado.usuarios:
    print(usuario.nome)