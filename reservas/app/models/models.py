from app.extensions import db

class Reserva(db.Model):
    __tablename__ = "reservas"

    id = db.Column(db.Integer, primary_key=True)
    num_sala = db.Column(db.Integer, nullable=False)  # ❌ removido o unique=True
    lab = db.Column(db.Boolean, nullable=False, default=False)
    data = db.Column(db.Date, nullable=False)
    turmas_id = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<Reserva sala={self.num_sala} data={self.data} turma={self.turmas_id} lab={self.lab}>"
