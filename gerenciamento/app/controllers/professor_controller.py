from app.extensions import db
from app.models.models import Professor
from datetime import datetime

# ----------------------------
# CRUD Professor
# ----------------------------

# 🟢 CREATE
def criar_professor(data):
    novo = Professor(
        nome=data["nome"],
        idade=data["idade"],
        materia=data["materia"],
        observacoes=data.get("observacoes")
    )
    db.session.add(novo)
    db.session.commit()
    return novo


# 🔵 READ - Listar todos
def listar_professores():
    return Professor.query.all()


# 🔵 READ - Buscar por ID
def buscar_professor(id):
    return Professor.query.get(id)


# 🟠 UPDATE
def atualizar_professor(id, data):
    professor = Professor.query.get(id)
    if not professor:
        return None

    professor.nome = data.get("nome", professor.nome)
    professor.idade = data.get("idade", professor.idade)
    professor.materia = data.get("materia", professor.materia)
    professor.observacoes = data.get("observacoes", professor.observacoes)

    db.session.commit()
    return professor


# 🔴 DELETE
def deletar_professor(id):
    professor = Professor.query.get(id)
    if not professor:
        return False

    db.session.delete(professor)
    db.session.commit()
    return True
