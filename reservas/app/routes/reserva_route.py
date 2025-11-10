from flask_restx import Namespace, Resource, fields
from app.controllers import reserva_controller

ns = Namespace("reservas", description="CRUD de reservas de sala (conforme contrato)")

reserva_model = ns.model("Reserva", {
    "num_sala": fields.Integer(required=True, description="Número da sala (único)"),
    "lab": fields.Boolean(required=True, description="Se é laboratório"),
    "data": fields.String(required=True, description="Data da reserva (YYYY-MM-DD ou DD/MM/YYYY)"),
    "turmas_id": fields.Integer(required=True, description="ID da turma"),
})

@ns.route("/")
class ReservaList(Resource):
    @ns.doc("listar_reservas")
    def get(self):
        """Lista todas as reservas"""
        return reserva_controller.listar_reservas()

    @ns.expect(reserva_model)
    @ns.doc("criar_reserva")
    def post(self):
        """Cria uma reserva"""
        return reserva_controller.criar_reserva(ns.payload)

@ns.route("/<int:id>")
@ns.param("id", "ID da reserva")
class ReservaDetail(Resource):
    @ns.doc("buscar_reserva")
    def get(self, id):
        """Busca uma reserva por ID"""
        return reserva_controller.buscar_reserva(id)

    @ns.doc("deletar_reserva")
    def delete(self, id):
        """Deleta uma reserva"""
        return reserva_controller.deletar_reserva(id)
