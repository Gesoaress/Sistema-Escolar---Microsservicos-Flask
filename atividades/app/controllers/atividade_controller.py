from app.extensions import db
from app.models.models import Atividade
from datetime import datetime
from app.services.gerenciamento_client import obter_turma, obter_professor

# ---------- CRUD de Atividades ----------

def listar_atividades():
    atividades = Atividade.query.all()
    return [
        {
            "id": a.id,
            "nome_atividade": a.nome_atividade,
            "descricao": a.descricao,
            "peso_porcento": a.peso_porcento,
            "data_entrega": a.data_entrega.strftime("%d/%m/%Y") if a.data_entrega else None,
            "turma_id": a.turma_id,
            "professor_id": a.professor_id,
        }
        for a in atividades
    ]


def criar_atividade(data):
    """
    Cria uma nova atividade validando turma e professor,
    e aceitando data em formato brasileiro (dd/mm/yyyy).
    """
    # Valida Turma e Professor via outro microserviço
    turma = obter_turma(data["turma_id"])
    prof = obter_professor(data["professor_id"])

    if not turma:
        return {"erro": f"Turma {data['turma_id']} não encontrada"}, 404
    if not prof:
        return {"erro": f"Professor {data['professor_id']} não encontrado"}, 404

    # Trata o formato da data (aceita tanto dd/mm/yyyy quanto yyyy-mm-dd)
    try:
        try:
            data_entrega = datetime.strptime(data["data_entrega"], "%d/%m/%Y").date()
        except ValueError:
            data_entrega = datetime.strptime(data["data_entrega"], "%Y-%m-%d").date()
    except Exception:
        return {"erro": "Formato de data inválido. Use dd/mm/yyyy ou yyyy-mm-dd."}, 400

    nova = Atividade(
        nome_atividade=data["nome_atividade"],
        descricao=data.get("descricao"),
        peso_porcento=data.get("peso_porcento"),
        data_entrega=data_entrega,
        turma_id=data["turma_id"],
        professor_id=data["professor_id"]
    )

    db.session.add(nova)
    db.session.commit()
    return {"message": "Atividade criada com sucesso!", "id": nova.id}, 201


def buscar_atividade(id):
    atividade = Atividade.query.get(id)
    if not atividade:
        return {"erro": "Atividade não encontrada"}, 404
    return {
        "id": atividade.id,
        "nome_atividade": atividade.nome_atividade,
        "descricao": atividade.descricao,
        "peso_porcento": atividade.peso_porcento,
        "data_entrega": atividade.data_entrega.strftime("%d/%m/%Y") if atividade.data_entrega else None,
        "turma_id": atividade.turma_id,
        "professor_id": atividade.professor_id,
    }


def deletar_atividade(id):
    atividade = Atividade.query.get(id)
    if not atividade:
        return {"erro": "Atividade não encontrada"}, 404

    db.session.delete(atividade)
    db.session.commit()
    return {"message": "Atividade deletada com sucesso!"}
