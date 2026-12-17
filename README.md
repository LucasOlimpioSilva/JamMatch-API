# JamMatch API

API REST da plataforma **JamMatch**, um protótipo desenvolvido como parte do projeto MVP da pós-graduação em Desenvolvimento Full Stack da PUC-Rio.

O JamMatch tem como proposta conectar músicos e bandas, facilitando a descoberta de parceiros musicais por meio de perfis, instrumentos e localização.

Esta primeira versão funcional (MVP 1.0) concentra-se no cadastro e na consulta de músicos e bandas, servindo como base para futuras funcionalidades da plataforma.

## Tecnologias utilizadas

- **Python 3.14** — linguagem de programação.
- **Flask** — framework para desenvolvimento da API.
- **Flask-OpenAPI3** — integração com OpenAPI e documentação Swagger.
- **SQLAlchemy** — ORM para interação com o banco de dados.
- **SQLite** — banco de dados relacional.
- **Pydantic** — validação e estruturação de dados.
- **Flask-Cors** — configuração de compartilhamento de recursos entre origens.

## Funcionalidades implementadas

### Músicos
- Cadastro de músicos.
- Consulta de todos os músicos cadastrados.
- Busca por nome.
- Filtro por instrumento musical.
- Consulta individual por ID.

### Bandas
- Cadastro de bandas vinculadas a um músico responsável.
- Associação de múltiplos instrumentos musicais.
- Consulta de todas as bandas cadastradas.
- Busca por nome.
- Filtro por instrumento musical.
- Consulta individual por ID.

### Instrumentos
- Catálogo de instrumentos musicais previamente cadastrado no banco de dados.
- Consulta de instrumentos.
- Busca por nome.
- Consulta individual por ID.

## Endpoints implementados

| Método | Rota | Descrição |
|---|---|---|
| GET | `/usuarios` | Lista e filtra músicos |
| POST | `/usuarios` | Cadastra um músico |
| GET | `/usuarios/{id}` | Consulta um músico por ID |
| GET | `/bandas` | Lista e filtra bandas |
| POST | `/bandas` | Cadastra uma banda |
| GET | `/bandas/{id}` | Consulta uma banda por ID |
| GET | `/instrumentos` | Lista e filtra instrumentos |
| GET | `/instrumentos/{id}` | Consulta um instrumento por ID |

## Estrutura do projeto

```text
JamMatch-API/
├── database/       # Gerado automaticamente na execução
├── model/          # Modelos das entidades e relacionamentos
├── Schema/         # Schemas de validação e estruturação de dados
├── app.py          # Inicialização e configuração da API
├── requirements.txt
├── .gitignore
└── README.md
```

## Instalação e configuração

### 1. Pré-requisitos

- Python 3.14 ou superior.
- Git.
- Visual Studio Code ou outro editor de código.

### 2. Clonar o repositório

```bash
git clone https://github.com/LucasOlimpioSilva/JamMatch-API.git
cd JamMatch-API
```

### 3. Criar o ambiente virtual

No Windows (PowerShell):

```powershell
py -3.14 -m venv .venv
```

### 4. Ativar o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Executando a aplicação

Com o ambiente virtual ativado, execute:

```powershell
python app.py
```

A aplicação estará disponível localmente em:

`http://127.0.0.1:5000/`

O diretório `database/` e o banco de dados SQLite são criados automaticamente durante a inicialização da aplicação.

## Documentação da API

A documentação interativa Swagger/OpenAPI está disponível em:

`http://127.0.0.1:5000/openapi`

Por meio dela, é possível visualizar as rotas implementadas, consultar os parâmetros, verificar os modelos de requisição e resposta e testar os endpoints diretamente.

## Status do projeto

**MVP 1.0 — Protótipo acadêmico concluído.**

Esta versão contempla a estrutura inicial da API, persistência de dados, validação de entradas, relacionamentos entre entidades e integração com o frontend.

Funcionalidades adicionais, como gerenciamento de integrantes de bandas, convites, conexões entre músicos e publicações, estão previstas para versões futuras.

## Autor

Lucas Olimpio

Projeto acadêmico — Pós-graduação em Desenvolvimento Full Stack, PUC-Rio.