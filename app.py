
from werkzeug.security import generate_password_hash
from flask_openapi3 import OpenAPI, Info
from model import Session, Usuario, Banda, Instrumento
from schemas.usuario import UsuarioSchema, UsuarioResponseSchema

info = Info(
    title="JamMatch API",
    version="1.0.0",
    description="API da plataforma JamMatch para conectar músicos e bandas."
)

app = OpenAPI(__name__, info=info)


@app.get("/")
def home():
    """Apresenta informações básicas da API."""
    return {
        "message": "Bem-vindo à API do JamMatch!",
        "status": "online"
    }


@app.post("/usuarios",
        responses={"201": UsuarioResponseSchema})
def add_usuario(body: UsuarioSchema):
    """Adiciona um novo usuario à base de dados"""
    
    usuario = Usuario(
        nome=body.nome,
        email=body.email,
        senha=generate_password_hash(body.senha),
        biografia=body.biografia,
        cidade=body.cidade,
        estado=body.estado)
    
    
    # criando conexão com a base
    session = Session()
    # adicionando usuário
    session.add(usuario)
    # efetivando o camando de adição de novo item na tabela
    session.commit()

    usuario_response = UsuarioResponseSchema.model_validate(usuario)
    
    session.close()

    return usuario_response.model_dump(mode="json"), 201


if __name__ == "__main__":
    app.run(debug=True)