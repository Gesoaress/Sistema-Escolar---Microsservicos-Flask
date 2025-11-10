from flask_restx import Namespace, Resource, fields
from app.controllers import atividade_controller

ns = Namespace("atividades", description="Operações relacionadas às atividades")

# Modelo para documentação Swagger
atividade_model = ns.model("Atividade", {
    "nome_atividade": fields.String(required=True, description="Nome da atividade"),
    "descricao": fields.String(description="Descrição da atividade"),
    "peso_porcento": fields.Integer(description="Peso da nota em %"),
    "data_entrega": fields.String(required=True, description="Data de entrega (YYYY-MM-DD)"),
    "turma_id": fields.Integer(required=True, description="ID da turma"),
    "professor_id": fields.Integer(required=True, description="ID do professor")
})


@ns.route("/")
class AtividadeList(Resource):
    @ns.doc("listar_atividades")
    def get(self):
        """Lista todas as atividades"""
        return atividade_controller.listar_atividades()

    @ns.expect(atividade_model)
    @ns.doc("criar_atividade")
    def post(self):
        """Cria uma nova atividade"""
        return atividade_controller.criar_atividade(ns.payload)


@ns.route("/<int:id>")
@ns.param("id", "O ID da atividade")
class AtividadeDetail(Resource):
    @ns.doc("buscar_atividade")
    def get(self, id):
        """Busca uma atividade pelo ID"""
        return atividade_controller.buscar_atividade(id)

    @ns.doc("deletar_atividade")
    def delete(self, id):
        """Deleta uma atividade"""
        return atividade_controller.deletar_atividade(id)
