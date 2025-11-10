from app.extensions import db
from app.models.models import Aluno
from datetime import datetime

# ----------------------------
# CRUD Aluno
# ----------------------------

# 🟢 CREATE
def criar_aluno(data):
    data_str = data["data_nascimento"]

    # tenta converter no formato internacional primeiro
    try:
        data_convertida = datetime.strptime(data_str, "%Y-%m-%d")
    except ValueError:
        # se falhar, tenta o formato brasileiro
        data_convertida = datetime.strptime(data_str, "%d/%m/%Y")

    novo_aluno = Aluno(
        nome=data["nome"],
        idade=data["idade"],
        data_nascimento=data_convertida,
        turma_id=data["turma_id"]
    )
    db.session.add(novo_aluno)
    db.session.commit()
    return novo_aluno


# 🔵 READ - Listar todos
def listar_alunos():
    """
    Retorna todos os alunos cadastrados no banco.
    """
    return Aluno.query.all()


# 🔵 READ - Buscar por ID
def buscar_aluno(id):
    """
    Busca um aluno pelo ID. Retorna None se não existir.
    """
    return Aluno.query.get(id)


# 🟠 UPDATE
def atualizar_aluno(id, data):
    """
    Atualiza os dados de um aluno existente.
    """
    aluno = Aluno.query.get(id)
    if not aluno:
        return None

    aluno.nome = data.get("nome", aluno.nome)
    aluno.idade = data.get("idade", aluno.idade)

    if "data_nascimento" in data:
        aluno.data_nascimento = datetime.strptime(data["data_nascimento"], "%Y-%m-%d")

    if "turma_id" in data:
        aluno.turma_id = data["turma_id"]

    db.session.commit()
    return aluno


# 🔴 DELETE
def deletar_aluno(id):
    """
    Remove um aluno pelo ID.
    """
    aluno = Aluno.query.get(id)
    if not aluno:
        return False

    db.session.delete(aluno)
    db.session.commit()
    return True
