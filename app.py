
from flask_openapi3 import OpenAPI, Info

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


if __name__ == "__main__":
    app.run(debug=True)
