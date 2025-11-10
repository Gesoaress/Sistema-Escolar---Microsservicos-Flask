from app.extensions import db


# ---------------------------
#  MODEL: PROFESSOR
# ---------------------------
class Professor(db.Model):
    __tablename__ = "professores"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    idade = db.Column(db.Integer, nullable=False)
    materia = db.Column(db.String(100), nullable=False)
    observacoes = db.Column(db.Text)

    # relacionamento 1:N -> Turmas
    turmas = db.relationship("Turma", backref="professor", lazy=True)

    def __repr__(self):
        return f"<Professor {self.nome}>"


# ---------------------------
#  MODEL: TURMA
# ---------------------------
class Turma(db.Model):
    __tablename__ = "turmas"

    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(100), nullable=False)
    ativo = db.Column(db.Boolean, default=True)

    # chave estrangeira
    professor_id = db.Column(db.Integer, db.ForeignKey("professores.id"), nullable=False)

    # relacionamento 1:N -> Alunos
    alunos = db.relationship("Aluno", backref="turma", lazy=True)

    def __repr__(self):
        return f"<Turma {self.descricao}>"


# ---------------------------
#  MODEL: ALUNO
# ---------------------------
class Aluno(db.Model):
    __tablename__ = "alunos"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    idade = db.Column(db.Integer, nullable=False)
    data_nascimento = db.Column(db.Date, nullable=False)

    # chave estrangeira
    turma_id = db.Column(db.Integer, db.ForeignKey("turmas.id"), nullable=False)

    def __repr__(self):
        return f"<Aluno {self.nome}>"
