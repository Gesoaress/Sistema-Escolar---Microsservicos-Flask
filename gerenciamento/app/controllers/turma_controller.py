from app.extensions import db
from app.models.models import Turma

# ----------------------------
# CRUD Turma
# ----------------------------

# 🟢 CREATE
def criar_turma(data):
    nova = Turma(
        descricao=data["descricao"],
        professor_id=data["professor_id"],
        ativo=data["ativo"]
    )
    db.session.add(nova)
    db.session.commit()
    return nova


# 🔵 READ - Listar todas
def listar_turmas():
    return Turma.query.all()


# 🔵 READ - Buscar por ID
def buscar_turma(id):
    return Turma.query.get(id)


# 🟠 UPDATE
def atualizar_turma(id, data):
    turma = Turma.query.get(id)
    if not turma:
        return None

    turma.descricao = data.get("descricao", turma.descricao)
    turma.professor_id = data.get("professor_id", turma.professor_id)
    turma.ativo = data.get("ativo", turma.ativo)

    db.session.commit()
    return turma


# 🔴 DELETE
def deletar_turma(id):
    turma = Turma.query.get(id)
    if not turma:
        return False

    db.session.delete(turma)
    db.session.commit()
    return True
