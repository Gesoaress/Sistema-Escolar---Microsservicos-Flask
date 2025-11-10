from flask import Flask
from flask_restx import Api
from app.extensions import db
import os



def create_app():
    app = Flask(__name__)

    # Banco SQLite isolado
    os.makedirs("/app/data", exist_ok=True)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////app/data/db.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    api = Api(
        app,
        version="1.0",
        title="Reservas API",
        description="Gerenciamento de reservas de salas e laboratórios",
        doc="/docs"
    )

    # Importa rotas
    from .routes.reserva_route import ns as reserva_ns
    api.add_namespace(reserva_ns, path="/reservas")

    with app.app_context():
        from app.models import models
        db.create_all()

    return app


app = create_app()

@app.route("/")
def home():
    return {"status": "ok", "service": "reservas"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
