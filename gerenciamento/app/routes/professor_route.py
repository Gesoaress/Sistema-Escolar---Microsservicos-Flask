from flask_restx import Namespace, Resource, fields
from app.controllers import professor_controller

ns = Namespace("professores", description="Operações relacionadas a professores")

professor_model = ns.model("Professor", {
    "id": fields.Integer(readonly=True, description="ID do professor"),
    "nome": fields.String(required=True, description="Nome do professor"),
    "idade": fields.Integer(required=True, description="Idade"),
    "materia": fields.String(required=True, description="Matéria lecionada"),
    "observacoes": fields.String(description="Observações adicionais")
})


@ns.route("")
class ProfessorList(Resource):
    @ns.marshal_list_with(professor_model)
    def get(self):
        """Lista todos os professores"""
        return professor_controller.listar_professores()

    @ns.expect(professor_model)
    @ns.marshal_with(professor_model, code=201)
    def post(self):
        """Cria um novo professor"""
        return professor_controller.criar_professor(ns.payload), 201


@ns.route("/<int:id>")
@ns.response(404, "Professor não encontrado")
@ns.param("id", "O identificador do professor")
class ProfessorDetail(Resource):
    @ns.marshal_with(professor_model)
    def get(self, id):
        """Obtém um professor pelo ID"""
        prof = professor_controller.buscar_professor(id)
        if not prof:
            ns.abort(404, "Professor não encontrado")
        return prof

    @ns.expect(professor_model)
    @ns.marshal_with(professor_model)
    def put(self, id):
        """Atualiza um professor existente"""
        prof = professor_controller.atualizar_professor(id, ns.payload)
        if not prof:
            ns.abort(404, "Professor não encontrado")
        return prof

    def delete(self, id):
        """Remove um professor"""
        deletado = professor_controller.deletar_professor(id)
        if not deletado:
            ns.abort(404, "Professor não encontrado")
        return {"message": "Professor removido com sucesso"}, 200
