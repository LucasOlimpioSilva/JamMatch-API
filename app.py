from flask import redirect
from flask_openapi3 import OpenAPI, Info, Tag
from flask_cors import CORS
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from werkzeug.security import generate_password_hash

from model import Session, Usuario, Banda, Instrumento
from schemas.usuario import UsuarioSchema, UsuarioResponseSchema, UsuarioPath, UsuarioQuery, UsuarioListResponseSchema
from schemas.resposta import ErrorSchema
from schemas.instrumento import InstrumentoResponseSchema, InstrumentoListResponseSchema, InstrumentoQuery, InstrumentoPath
from schemas.banda import BandaSchema, BandaResponseSchema, BandaQuery, BandaPath, BandaListResponseSchema


info = Info(
    title="JamMatch API",
    version="1.0.0",
    description="API da plataforma JamMatch para conectar músicos e bandas."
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
    description="Consulta de instrumentos musicais."
)

app = OpenAPI(__name__, info=info)

CORS(app, origins="*")


@app.get("/")
def home():
    """Redireciona o acesso à raiz da API para a documentação Swagger."""
    return redirect("/openapi/swagger")


@app.post("/usuarios", tags=[usuario_tag],
        responses={"201": UsuarioResponseSchema,  "400": ErrorSchema, "404":ErrorSchema ,"409":ErrorSchema, "500": ErrorSchema})
def add_usuario(body: UsuarioSchema):
    """Cadastra um novo usuário na plataforma."""   
    
    # Abre uma sessão com o banco de dados.
    session = Session()
    
    try:

        if len(body.instrumentos) != len(set(body.instrumentos)):
            error_msg = "Não é permitido informar instrumentos duplicados"
            return {"message": error_msg}, 400
        
        # Busca no banco os instrumentos correspondentes aos IDs recebidos na requisição.
        instrumentos = session.query(Instrumento).filter(Instrumento.id.in_(body.instrumentos)).all()

        if len(instrumentos) != len(body.instrumentos):
            error_msg = "Um ou mais instrumentos não existem"
            return {"message": error_msg}, 404

        # Cria uma instância de Usuario, associando os instrumentos encontrados.
        usuario = Usuario(
            nome=body.nome,
            email=body.email,
            senha=generate_password_hash(body.senha),
            biografia=body.biografia,
            cidade=body.cidade,
            estado=body.estado,
            instrumentos=instrumentos)
        
        # Adiciona o usuário à sessão e confirma a transação no banco de dados.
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

    # Inicializa a lista que armazenará os usuários convertidos.
    usuarios_response = []

    try:

        # Cria uma consulta inicial de todos os usuários cadastrados.
        consulta = session.query(Usuario)

        # Se um nome for informado, aplica um filtro de correspondência parcial, ignorando maiúsculas e minúsculas.

        if query.nome:
            consulta = consulta.filter(Usuario.nome.ilike(f"%{query.nome}%"))

        if query.instrumento_id:
            consulta = consulta.filter(Usuario.instrumentos.any(Instrumento.id == query.instrumento_id))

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

    # Recupera o ID recebido na URL.
    usuario_id = path.id

    try:
        # Consulta o banco procurando um usuário com o ID informado.
        usuario = session.query(Usuario).filter(Usuario.id == usuario_id).first()

        # Retorna 404 caso nenhum usuário seja encontrado.
        if not usuario:
            error_msg = "Usuário não encontrado na base de dados"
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

    # Inicializa a lista que armazenará os instrumentos convertidos.
    instrumentos_response = []

    try:

        # Cria uma consulta inicial de todos os instrumentos cadastrados.
        consulta = session.query(Instrumento)

        # Se um nome for informado, aplica um filtro de correspondência parcial, ignorando maiúsculas e minúsculas.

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

    # Recupera o ID recebido na URL.
    instrumento_id = path.id

    try:
        # Consulta o banco procurando um instrumento com o ID informado.
        instrumento = session.query(Instrumento).filter(Instrumento.id == instrumento_id).first()

        # Retorna 404 caso nenhum instrumento seja encontrado.
        if not instrumento:
            error_msg = "Instrumento não encontrado na base de dados"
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

@app.post("/bandas", tags=[banda_tag],
          responses={"201": BandaResponseSchema,"400": ErrorSchema, "404": ErrorSchema, "500": ErrorSchema})
def add_banda(body: BandaSchema):
    """Cadastra uma nova banda na plataforma."""

    # Abre uma sessão com o banco de dados.
    session = Session()

    try:

        if len(body.instrumentos) != len(set(body.instrumentos)):
            error_msg = "Não é permitido informar instrumentos duplicados"
            return {"message": error_msg}, 400

        # Verifica se o usuário criador existe.
        usuario = session.query(Usuario).filter(Usuario.id == body.usuario_id).first()

        if not usuario:
            error_msg = "Usuário inexistente"
            return {"message": error_msg}, 404

        # Busca os instrumentos informados no banco de dados.
        instrumentos = session.query(Instrumento).filter(Instrumento.id.in_(body.instrumentos)).all()

        # Verifica se todos os instrumentos informados existem.
        if len(instrumentos) != len(body.instrumentos):
            error_msg = "Um ou mais instrumentos não existem"
            return {"message": error_msg}, 404

        # Cria uma instância de Banda associada ao usuário criador e aos instrumentos informados.
        banda = Banda(
            nome=body.nome,
            descricao=body.descricao,
            cidade=body.cidade,
            estado=body.estado,
            usuario_id=body.usuario_id,
            instrumentos=instrumentos
        )

        # Adiciona a banda à sessão e confirma a transação no banco de dados.
        session.add(banda)
        session.commit()

        # Converte a banda para o schema de resposta.
        
        banda_response = BandaResponseSchema.model_validate(banda)
        return banda_response.model_dump(mode="json"), 201

    except SQLAlchemyError:
        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500

    finally:
        session.close()

@app.get("/bandas", tags=[banda_tag],
         responses={"200": BandaListResponseSchema, "500": ErrorSchema})
def listar_bandas(query: BandaQuery):
    """Lista todas as bandas cadastradas ou filtra pelo nome."""

    # Abre uma sessão com o banco de dados.
    session = Session()

    try:
        # Cria uma consulta inicial de todas as bandas cadastradas.
        consulta = session.query(Banda)

        # Se um nome for informado, aplica um filtro de correspondência parcial, ignorando maiúsculas e minúsculas.
        if query.nome:
            consulta = consulta.filter(Banda.nome.ilike(f"%{query.nome}%"))

        if query.instrumento_id:
            consulta = consulta.filter(Banda.instrumentos.any(Instrumento.id == query.instrumento_id))

        bandas = consulta.all()

        # Inicializa a lista que armazenará as bandas convertidas.
        bandas_response = []

        # Converte cada registro do banco para o schema de resposta.
        for banda in bandas:
            banda_response = BandaResponseSchema.model_validate(banda)
            bandas_response.append(banda_response)

        # Serializa os objetos Pydantic em dicionários compatíveis com JSON.
        return [banda.model_dump(mode="json") for banda in bandas_response], 200

    except SQLAlchemyError:
        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500

    finally:
        session.close()

@app.get("/bandas/<id>", tags=[banda_tag],
         responses={"200": BandaResponseSchema, "404": ErrorSchema, "500": ErrorSchema})
def buscar_banda(path: BandaPath):
    """Busca uma banda cadastrada pelo seu ID."""

    # Abre uma sessão com o banco de dados.
    session = Session()

    # Recupera o ID informado no parâmetro da URL.
    banda_id = path.id

    try:
        # Consulta o banco procurando uma banda com o ID informado.
        banda = session.query(Banda).filter(Banda.id == banda_id).first()

        # Retorna 404 caso nenhuma banda seja encontrada.
        if not banda:
            error_msg = "Banda não encontrada na base de dados"
            return {"message": error_msg}, 404

        # Converte o registro encontrado para o schema de resposta.
        banda_response = BandaResponseSchema.model_validate(banda)
        return banda_response.model_dump(mode="json"), 200

    except SQLAlchemyError:
        error_msg = "Erro interno ao acessar o banco de dados"
        session.rollback()
        return {"message": error_msg}, 500

    finally:
        session.close()

if __name__ == "__main__":
    app.run(debug=True)