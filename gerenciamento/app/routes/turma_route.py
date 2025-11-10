from flask_restx import Namespace, Resource, fields
from app.controllers import turma_controller

from app.models.models import Turma
from app.models.models import Aluno
from app.routes.models_swagger import aluno_model, turma_model



ns = Namespace("turmas", description="Operações relacionadas a turmas")

turma_model = ns.model("Turma", {
    "id": fields.Integer(readonly=True, description="ID da turma"),
    "descricao": fields.String(required=True, description="Descrição da turma"),
    "professor_id": fields.Integer(required=True, description="ID do professor responsável"),
    "ativo": fields.Boolean(required=True, description="Se a turma está ativa")
})


@ns.route("")
class TurmaList(Resource):
    @ns.marshal_list_with(turma_model)
    def get(self):
        """Lista todas as turmas"""
        return turma_controller.listar_turmas()

    @ns.expect(turma_model)
    @ns.marshal_with(turma_model, code=201)
    def post(self):
        """Cria uma nova turma"""
        return turma_controller.criar_turma(ns.payload), 201


@ns.route("/<int:id>")
@ns.response(404, "Turma não encontrada")
@ns.param("id", "O identificador da turma")
class TurmaDetail(Resource):
    @ns.marshal_with(turma_model)
    def get(self, id):
        """Obtém uma turma pelo ID"""
        turma = turma_controller.buscar_turma(id)
        if not turma:
            ns.abort(404, "Turma não encontrada")
        return turma

    @ns.expect(turma_model)
    @ns.marshal_with(turma_model)
    def put(self, id):
        """Atualiza uma turma existente"""
        turma = turma_controller.atualizar_turma(id, ns.payload)
        if not turma:
            ns.abort(404, "Turma não encontrada")
        return turma

    def delete(self, id):
        """Remove uma turma"""
        deletado = turma_controller.deletar_turma(id)
        if not deletado:
            ns.abort(404, "Turma não encontrada")
        return {"message": "Turma removida com sucesso"}, 200

    
@ns.route("/<int:turma_id>/alunos")
@ns.response(404, "Turma não encontrada")
@ns.param("turma_id", "ID da turma para listar alunos")
class AlunosPorTurma(Resource):
    @ns.marshal_list_with(aluno_model)
    def get(self, turma_id):
        """
        Retorna todos os alunos pertencentes a uma turma específica
        """
        turma = Turma.query.get(turma_id)
        if not turma:
            ns.abort(404, "Turma não encontrada")
        return turma.alunos

