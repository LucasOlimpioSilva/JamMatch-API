
from werkzeug.security import generate_password_hash
from flask_openapi3 import OpenAPI, Info, Tag
from model import Session, Usuario, Banda, Instrumento
from schemas.usuario import UsuarioSchema, UsuarioResponseSchema, UsuarioPath, UsuarioQuery, UsuarioListResponseSchema
from schemas.resposta import ErrorSchema
from schemas.instrumento import InstrumentoResponseSchema, InstrumentoListResponseSchema, InstrumentoQuery, InstrumentoPath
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
    """Cadastra um novo usuário na plataforma."""

    # Cria uma instância de Usuario com os dados recebidos.
    usuario = Usuario(
        nome=body.nome,
        email=body.email,
        senha=generate_password_hash(body.senha),
        biografia=body.biografia,
        cidade=body.cidade,
        estado=body.estado)
    
    
    # Abre uma sessão com o banco de dados.
    session = Session()
    
    try:
        
        # Adiciona o usuário à sessão e persiste o registro no banco.
        session.add(usuario)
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
         responses={"200":UsuarioListResponseSchema, "500": ErrorSchema})
def listar_usuarios(query: UsuarioQuery):
    """Lista todos os usuários cadastrados ou filtra pelo nome."""

    # Abre uma sessão com o banco de dados.
    session = Session()

    # Inicializa a lista que armazenará os usuários convertidos para o schema de resposta.
    usuarios_response = []

    try:

        # Cria uma consulta inicial de todos os usuários cadastrados.
        consulta = session.query(Usuario)

        # Caso um nome seja informado, adiciona um filtro de correspondência parcial, sem diferenciar letras maiúsculas e minúsculas.

        if query.nome:
            consulta = consulta.filter(Usuario.nome.ilike(f"%{query.nome}%"))

        usuarios = consulta.all()
        
        # Converte cada registro do banco para o schema de resposta.
        for usuario in usuarios:
            usuario_response = UsuarioResponseSchema.model_validate(usuario)
            usuarios_response.append(usuario_response)

        # Serializa os objetos Pydantic em dicionários compatíveis com JSON.
        resposta = [usuario.model_dump(mode="json") for usuario in usuarios_response]
        return resposta, 200
    
    except SQLAlchemyError:

        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500

    finally:
        session.close()


@app.get("/usuarios/<id>", tags=[usuario_tag],
         responses={"200": UsuarioResponseSchema,"404": ErrorSchema, "500": ErrorSchema})

def buscar_usuario(path: UsuarioPath):
    """Busca um usuário cadastrado pelo seu ID."""

    # Abre uma sessão com o banco de dados.
    session = Session()

    # Recupera o ID informado no parâmetro da URL.
    usuario_id = path.id

    try:
        # Consulta o banco procurando um usuário com o ID informado.
        usuario = session.query(Usuario).filter(Usuario.id == usuario_id).first()

        # Retorna 404 caso nenhum usuário seja encontrado.
        if not usuario:
            error_msg = "Usuario não encontrado na base"
            return {"message": error_msg}, 404
        
        # Converte o registro encontrado para o schema de resposta.
        usuario_response = UsuarioResponseSchema.model_validate(usuario)
        
        # Serializa os dados para JSON e retorna HTTP 200.
        return usuario_response.model_dump(mode="json"), 200
        
    except SQLAlchemyError:
        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500

    finally:
        session.close()

@app.get("/instrumentos", tags=[instrumento_tag],
         responses={"200":InstrumentoListResponseSchema, "500": ErrorSchema})
def listar_instrumentos(query: InstrumentoQuery):
    """Lista todos os instrumentos cadastrados ou filtra pelo nome."""

    # Abre uma sessão com o banco de dados.
    session = Session()

    # Inicializa a lista que armazenará os instrumentos convertidos para o schema de resposta.
    instrumentos_response = []

    try:

        # Cria uma consulta inicial de todos os instrumentos cadastrados.
        consulta = session.query(Instrumento)

        # Caso um nome seja informado, adiciona um filtro de correspondência parcial, sem diferenciar letras maiúsculas e minúsculas.

        if query.nome:
            consulta = consulta.filter(Instrumento.nome.ilike(f"%{query.nome}%"))

        instrumentos = consulta.all()
        
        # Converte cada registro do banco para o schema de resposta.
        for instrumento in instrumentos:
            instrumento_response = InstrumentoResponseSchema.model_validate(instrumento)
            instrumentos_response.append(instrumento_response)

        # Serializa os objetos Pydantic em dicionários compatíveis com JSON.
        resposta = [instrumento.model_dump(mode="json") for instrumento in instrumentos_response]
        return resposta, 200
    
    except SQLAlchemyError:

        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500

    finally:
        session.close()

@app.get("/instrumentos/<id>", tags=[instrumento_tag],
         responses={"200":InstrumentoResponseSchema, "500": ErrorSchema, "404": ErrorSchema})
def busca_instrumento_por_id(path: InstrumentoPath):
    """Busca um instrumento cadastrado pelo seu ID."""

    # Abre uma sessão com o banco de dados.
    session = Session()

     # Recupera o ID informado no parâmetro da URL.
    instrumento_id = path.id

    try:
        # Consulta o banco procurando um instrumento com o ID informado.
        instrumento = session.query(Instrumento).filter(Instrumento.id == instrumento_id).first()

        # Retorna 404 caso nenhum instrumento seja encontrado.
        if not instrumento:
            error_msg = "Instrumento não encontrado na base"
            return {"message": error_msg}, 404
                
        # Converte o registro encontrado para o schema de resposta.
        instrumento_response = InstrumentoResponseSchema.model_validate(instrumento)
        
        # Serializa os dados para JSON e retorna HTTP 200.
        return instrumento_response.model_dump(mode="json"), 200
    
    except SQLAlchemyError:
        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500
    
    finally:
        session.close()


if __name__ == "__main__":
    app.run(debug=True)