from app.extensions import db
from app.models.models import Reserva
from datetime import datetime
from sqlalchemy.exc import IntegrityError

def _parse_data(valor: str):
    # aceita "YYYY-MM-DD" e "DD/MM/YYYY"
    try:
        return datetime.strptime(valor, "%Y-%m-%d").date()
    except ValueError:
        return datetime.strptime(valor, "%d/%m/%Y").date()

def criar_reserva(data):
    # validação de campos obrigatórios
    obrig = ["num_sala", "lab", "data", "turmas_id"]
    faltando = [c for c in obrig if c not in data]
    if faltando:
        return {"erro": f"Campos obrigatórios ausentes: {', '.join(faltando)}"}, 400

    try:
        nova = Reserva(
            num_sala=int(data["num_sala"]),
            lab=bool(data["lab"]),
            data=_parse_data(data["data"]),
            turmas_id=int(data["turmas_id"]),
        )
        db.session.add(nova)
        db.session.commit()
        return {"mensagem": "Reserva criada com sucesso", "id": nova.id}, 201

    except ValueError:
        return {"erro": "Tipos inválidos (verifique num_sala, lab, data, turmas_id). Data aceita: YYYY-MM-DD ou DD/MM/YYYY"}, 400
    except IntegrityError:
        db.session.rollback()
        return {"erro": "num_sala já está em uso (chave única)."}, 409
    except Exception as e:
        db.session.rollback()
        return {"erro": f"Falha ao criar reserva: {str(e)}"}, 500

def listar_reservas():
    reservas = Reserva.query.all()
    return [
        {
            "id": r.id,
            "num_sala": r.num_sala,
            "lab": r.lab,
            "data": r.data.strftime("%Y-%m-%d"),
            "turmas_id": r.turmas_id,
        } for r in reservas
    ], 200

def buscar_reserva(id):
    r = Reserva.query.get(id)
    if not r:
        return {"erro": "Reserva não encontrada"}, 404
    return {
        "id": r.id,
        "num_sala": r.num_sala,
        "lab": r.lab,
        "data": r.data.strftime("%Y-%m-%d"),
        "turmas_id": r.turmas_id,
    }, 200

def deletar_reserva(id):
    r = Reserva.query.get(id)
    if not r:
        return {"erro": "Reserva não encontrada"}, 404
    db.session.delete(r)
    db.session.commit()
    return {"mensagem": "Reserva deletada com sucesso"}, 200
