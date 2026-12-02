# JamMatch API

API backend da plataforma **JamMatch**, um projeto desenvolvido como MVP para a pós-graduação em Desenvolvimento Full Stack da PUC-Rio.

O JamMatch tem como objetivo conectar músicos e bandas, permitindo a criação de perfis musicais, busca por instrumentos e estilos musicais, solicitações de conexão e compartilhamento de publicações.

## Tecnologias utilizadas

- **Python 3.14** — linguagem de programação.
- **Flask** — framework para desenvolvimento da API.
- **Flask-OpenAPI3** — integração com OpenAPI e documentação Swagger.
- **SQLAlchemy** — ORM para interação com o banco de dados.
- **SQLite** — banco de dados relacional.
- **Pydantic** — validação e estruturação de dados.
- **Flask-Cors** — configuração de compartilhamento de recursos entre origens.

## Estrutura do projeto

```text
JamMatch-API/
├── .venv/
├── app.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Instalação e configuração

### 1. Pré-requisitos

- Python 3.14 ou superior.
- Git.
- Visual Studio Code ou outro editor de código.

### 2. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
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

A API estará disponível localmente em:

```text
http://127.0.0.1:5000/
```

## Documentação da API

A documentação interativa Swagger está disponível em:

```text
http://127.0.0.1:5000/openapi/
```

Por meio dela será possível visualizar e testar as rotas implementadas na API.

## Status do projeto

**Em desenvolvimento.**

As funcionalidades e os endpoints serão implementados gradualmente durante a construção do MVP.

## Autor

Lucas Olimpio

Projeto acadêmico — Pós-graduação em Desenvolvimento Full Stack, PUC-Rio.