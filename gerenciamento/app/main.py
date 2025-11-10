from flask import Flask
from flask_restx import Api
import os
from app.extensions import db



def create_app():
    app = Flask(__name__)

    # SQLite por serviço (persistido no volume ./data)
    os.makedirs("/app/data", exist_ok=True)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////app/data/db.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    # Swagger/Docs com Flask-RESTX
    api = Api(
        app,
        version="1.0",
        title="Gerenciamento API",
        description="Serviço de Gerenciamento (Alunos, Professores, Turmas)",
        doc="/docs"
    )

    # Registrar rotas (somente health por enquanto)
    from .routes.health import ns as health_ns
    api.add_namespace(health_ns, path="/health")

    from .routes.aluno_route import ns as aluno_ns
    api.add_namespace(aluno_ns, path="/alunos")

    from .routes.professor_route import ns as professor_ns
    api.add_namespace(professor_ns, path="/professores")

    from .routes.turma_route import ns as turma_ns
    api.add_namespace(turma_ns, path="/turmas")



    

    # criar tabelas
    with app.app_context():
        from app.models import models  # importar modelos para criar tabelas
        db.create_all()

    return app


app = create_app()

# ✅ A rota raiz deve estar fora da função create_app()
@app.route("/")
def home():
    return {"status": "ok", "service": "gerenciamento"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
