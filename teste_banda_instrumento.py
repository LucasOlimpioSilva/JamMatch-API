from model import Session, Banda, Instrumento, Usuario

session = Session()

usuario1 = Usuario(
    nome = "Lucas",
    email = "Lucass@email.com",
    senha = "1234"
)

banda1 = Banda(
    nome = "Os metaleiros",
    cidade = "Rio de janeiro",
    estado = "RJ",
    criador = usuario1
)

instrumento2 = Instrumento(
    nome = "Violão"
)

session.add(banda1)
session.add(instrumento2)

banda1.instrumentos.append(instrumento2)

session.commit()

banda_consultada = session.query(Banda).first()

print(banda_consultada.criador.nome)

for instrumento in banda_consultada.instrumentos:
    print(instrumento.nome)