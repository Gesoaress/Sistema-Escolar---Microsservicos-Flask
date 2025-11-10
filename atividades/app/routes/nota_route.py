from flask_restx import Namespace, Resource, fields
from app.controllers import nota_controller

ns = Namespace("notas", description="Operações relacionadas às notas")

nota_model = ns.model("Nota", {
    "nota": fields.Float(required=True, description="Valor da nota"),
    "aluno_id": fields.Integer(required=True, description="ID do aluno"),
    "atividade_id": fields.Integer(required=True, description="ID da atividade")
})


@ns.route("/")
class NotaList(Resource):
    @ns.doc("listar_notas")
    def get(self):
        """Lista todas as notas"""
        return nota_controller.listar_notas()

    @ns.expect(nota_model)
    @ns.doc("criar_nota")
    def post(self):
        """Cria uma nova nota"""
        return nota_controller.criar_nota(ns.payload)


@ns.route("/<int:id>")
@ns.param("id", "O ID da nota")
class NotaDetail(Resource):
    @ns.doc("buscar_nota")
    def get(self, id):
        """Busca uma nota pelo ID"""
        return nota_controller.buscar_nota(id)

    @ns.doc("deletar_nota")
    def delete(self, id):
        """Deleta uma nota"""
        return nota_controller.deletar_nota(id)
