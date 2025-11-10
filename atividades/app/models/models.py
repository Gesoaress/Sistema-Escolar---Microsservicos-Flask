from app.extensions import db
from datetime import date

# ---------------------
# TABELA ATIVIDADE
# ---------------------
class Atividade(db.Model):
    __tablename__ = "atividades"

    id = db.Column(db.Integer, primary_key=True)
    nome_atividade = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.String(100))
    peso_porcento = db.Column(db.Integer)
    data_entrega = db.Column(db.Date)
    turma_id = db.Column(db.Integer)
    professor_id = db.Column(db.Integer)

    def __repr__(self):
        return f"<Atividade {self.nome_atividade}>"


# ---------------------
# TABELA NOTA
# ---------------------
class Nota(db.Model):
    __tablename__ = "notas"

    id = db.Column(db.Integer, primary_key=True)
    nota = db.Column(db.Float, nullable=False)
    aluno_id = db.Column(db.Integer, nullable=False)
    atividade_id = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<Nota aluno={self.aluno_id} atividade={self.atividade_id} valor={self.nota}>"
