from app.extensions import db
from app.models.models import Nota, Atividade
from app.services.gerenciamento_client import obter_aluno

# ---------- CRUD de Notas ----------

def listar_notas():
    notas = Nota.query.all()
    return [
        {
            "id": n.id,
            "nota": n.nota,
            "aluno_id": n.aluno_id,
            "atividade_id": n.atividade_id
        }
        for n in notas
    ]


def criar_nota(data):
    """
    Cria uma nova nota com validações:
    - Verifica se o aluno existe (via serviço Gerenciamento)
    - Verifica se a atividade existe (localmente)
    """

    # 1️⃣ Validação do aluno (via microserviço Gerenciamento)
    aluno = obter_aluno(data["aluno_id"])
    if not aluno:
        return {"erro": f"Aluno {data['aluno_id']} não encontrado no serviço de gerenciamento"}, 404

    # 2️⃣ Validação da atividade (no próprio serviço)
    atividade = Atividade.query.get(data["atividade_id"])
    if not atividade:
        return {"erro": f"Atividade {data['atividade_id']} não encontrada"}, 404

    # 3️⃣ Criação da nota
    nova = Nota(
        nota=data["nota"],
        aluno_id=data["aluno_id"],
        atividade_id=data["atividade_id"]
    )

    db.session.add(nova)
    db.session.commit()

    return {"message": "Nota registrada com sucesso!", "id": nova.id}, 201


def buscar_nota(id):
    nota = Nota.query.get(id)
    if not nota:
        return {"erro": "Nota não encontrada"}, 404
    return {
        "id": nota.id,
        "nota": nota.nota,
        "aluno_id": nota.aluno_id,
        "atividade_id": nota.atividade_id
    }


def deletar_nota(id):
    nota = Nota.query.get(id)
    if not nota:
        return {"erro": "Nota não encontrada"}, 404

    db.session.delete(nota)
    db.session.commit()
    return {"message": "Nota deletada com sucesso!"}
