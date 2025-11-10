from flask import Flask
from flask_restx import Api
import os
from app.extensions import db

def create_app():
    app = Flask(__name__)

    # Banco SQLite (persistido dentro do container)
    os.makedirs("/app/data", exist_ok=True)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////app/data/db.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Inicializa o banco
    db.init_app(app)

    # Swagger (documentação automática)
    api = Api(
        app,
        version="1.0",
        title="Atividades e Notas API",
        description="Serviço de controle de atividades e notas de alunos",
        doc="/docs"
    )

    # Importar rotas (serão criadas depois)
    from .routes.health import ns as health_ns
    api.add_namespace(health_ns, path="/health")

    from .routes.atividade_route import ns as atividade_ns
    from .routes.nota_route import ns as nota_ns

    api.add_namespace(atividade_ns, path="/atividades")
    api.add_namespace(nota_ns, path="/notas")


    # Criar tabelas
    with app.app_context():
        from app.models import models
        db.create_all()

    return app


# Instancia o app principal
app = create_app()

# Rota inicial simples
@app.route("/")
def home():
    return {"status": "ok", "service": "atividades"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
