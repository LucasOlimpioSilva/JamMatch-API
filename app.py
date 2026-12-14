
from werkzeug.security import generate_password_hash
from flask_openapi3 import OpenAPI, Info, Tag
from model import Session, Usuario, Banda, Instrumento
from schemas.usuario import UsuarioSchema, UsuarioResponseSchema, UsuarioPath
from schemas.resposta import ErrorSchema
from sqlalchemy.exc import IntegrityError, SQLAlchemyError


info = Info(
    title="JamMatch API",
    version="1.0.0",
    description="API da plataforma JamMatch para conectar músicos e bandas."
)

home_tag = Tag(
    name="Documentação",
    description="Informações e documentação da API."
)

usuario_tag = Tag(
    name="Usuários",
    description="Cadastro e consulta de músicos na plataforma."
)

banda_tag = Tag(
    name="Bandas",
    description="Cadastro e consulta de bandas na plataforma."
)

instrumento_tag = Tag(
    name="Instrumentos",
    description="Consulta e gerenciamento de instrumentos musicais."
)

app = OpenAPI(__name__, info=info)


@app.get("/", tags=[home_tag])
def home():
    """Apresenta informações básicas da API."""
    return {
        "message": "Bem-vindo à API do JamMatch!",
        "status": "online"
    }


@app.post("/usuarios", tags=[usuario_tag],
        responses={"201": UsuarioResponseSchema,"409":ErrorSchema, "500": ErrorSchema})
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
    
    try:
        
        # adicionando usuário
        session.add(usuario)
        # efetivando o camando de adição de novo item na tabela
        session.commit()

        usuario_response = UsuarioResponseSchema.model_validate(usuario)
        return usuario_response.model_dump(mode="json"), 201
    
    except IntegrityError:
        error_msg = "E-mail duplicado"
        session.rollback()
        return {"message": error_msg}, 409

    except SQLAlchemyError:
        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500

    finally:

        session.close()


@app.get("/usuarios", tags=[usuario_tag],
         responses={"500": ErrorSchema})
def listar_usuarios():
    """Lista todos os usuario da base de dados"""

    # criando conexão com a base
    session = Session()
    usuarios_response = []

    try:
        # Consulta todos os usuarios do banco e armazena em "resposta"
        for usuario in session.query(Usuario).all():
            usuario_response = UsuarioResponseSchema.model_validate(usuario)
            usuarios_response.append(usuario_response)

        resposta = [usuario.model_dump(mode="json") for usuario in usuarios_response]
        return resposta, 200
    
    except SQLAlchemyError:

        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500

    finally:
        session.close()


@app.get("/usuarios/<id>", tags=[usuario_tag],
         responses={
    "200": UsuarioResponseSchema,
    "404": ErrorSchema,
    "500": ErrorSchema})

def buscar_usuario(path: UsuarioPath):
    '''Busca usuario pelo ID'''

    # criando conexão com a base
    session = Session()

    usuario_id = path.id

    try:
        usuario = session.query(Usuario).filter(Usuario.id == usuario_id).first()

        if not usuario:
            error_msg = "Usuario não encontrado na base"
            return {"message": error_msg}, 404
        
        usuario_response = UsuarioResponseSchema.model_validate(usuario)
        return usuario_response.model_dump(mode="json"), 200
        
    except SQLAlchemyError:
        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500

    finally:
        session.close()


if __name__ == "__main__":
    app.run(debug=True)