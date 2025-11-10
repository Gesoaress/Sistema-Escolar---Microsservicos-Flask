from flask_restx import Namespace, Resource, fields
from app.controllers import aluno_controller
from app.models.models import Aluno, Turma, Professor
from app.routes.models_swagger import aluno_detalhado_model
from app.routes.models_swagger import api_temp






# Define um namespace para agrupar as rotas no Swagger
ns = Namespace("alunos", description="Operações relacionadas a alunos")
ns.models["AlunoDetalhado"] = aluno_detalhado_model


# Modelo Swagger (estrutura esperada no POST/PUT)
aluno_model = ns.model("Aluno", {
    "id": fields.Integer(readonly=True, description="ID do aluno"),
    "nome": fields.String(required=True, description="Nome do aluno"),
    "idade": fields.Integer(required=True, description="Idade"),
    "data_nascimento": fields.String(required=True, description="Data de nascimento (YYYY-MM-DD)"),
    "turma_id": fields.Integer(required=True, description="ID da turma vinculada")
})


@ns.route("")
class AlunoList(Resource):
    @ns.marshal_list_with(aluno_model)
    def get(self):
        """Lista todos os alunos"""
        alunos = aluno_controller.listar_alunos()
        return alunos

    @ns.expect(aluno_model)
    @ns.marshal_with(aluno_model, code=201)
    def post(self):
        """Cria um novo aluno"""
        data = ns.payload
        novo = aluno_controller.criar_aluno(data)
        return novo, 201


@ns.route("/<int:id>")
@ns.response(404, "Aluno não encontrado")
@ns.param("id", "O identificador do aluno")
class AlunoDetail(Resource):
    @ns.marshal_with(aluno_model)
    def get(self, id):
        """Obtém um aluno pelo ID"""
        aluno = aluno_controller.buscar_aluno(id)
        if not aluno:
            ns.abort(404, "Aluno não encontrado")
        return aluno

    @ns.expect(aluno_model)
    @ns.marshal_with(aluno_model)
    def put(self, id):
        """Atualiza um aluno existente"""
        data = ns.payload
        aluno = aluno_controller.atualizar_aluno(id, data)
        if not aluno:
            ns.abort(404, "Aluno não encontrado")
        return aluno

    def delete(self, id):
        """Remove um aluno"""
        deletado = aluno_controller.deletar_aluno(id)
        if not deletado:
            ns.abort(404, "Aluno não encontrado")
        return {"message": "Aluno removido com sucesso"}, 200

@ns.route("/<int:aluno_id>/turma")
@ns.response(404, "Aluno não encontrado")
@ns.param("aluno_id", "ID do aluno para consultar a turma e o professor")
class TurmaDoAluno(Resource):
    @ns.marshal_with(aluno_detalhado_model)
    def get(self, aluno_id):
        """
        Retorna a turma e o professor de um aluno específico
        """
        aluno = Aluno.query.get(aluno_id)
        if not aluno:
            ns.abort(404, "Aluno não encontrado")

        turma = aluno.turma
        professor = turma.professor if turma else None

        return {
            "aluno": {
                "id": aluno.id,
                "nome": aluno.nome,
                "idade": aluno.idade,
                "data_nascimento": aluno.data_nascimento.strftime("%Y-%m-%d"),
                "turma_id": aluno.turma_id
            },
            "turma": {
                "id": turma.id,
                "descricao": turma.descricao,
                "ativo": turma.ativo,
                "professor": {
                    "id": professor.id,
                    "nome": professor.nome,
                    "materia": professor.materia
                } if professor else None
            } if turma else None
        }

