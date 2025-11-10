from flask_restx import fields, Namespace

api_temp = Namespace("temp")

# 🔹 Modelo Professor
professor_model = api_temp.model("Professor", {
    "id": fields.Integer(readonly=True, description="ID do professor"),
    "nome": fields.String(description="Nome do professor"),
    "materia": fields.String(description="Matéria lecionada")
})

# 🔹 Modelo Turma (somente referencia Professor, nunca Aluno)
turma_model = api_temp.model("Turma", {
    "id": fields.Integer(readonly=True, description="ID da turma"),
    "descricao": fields.String(required=True, description="Descrição da turma"),
    "ativo": fields.Boolean(description="Status da turma"),
    "professor": fields.Nested(professor_model, skip_none=True)
})

# 🔹 Modelo Aluno (somente referencia Turma)
aluno_model = api_temp.model("Aluno", {
    "id": fields.Integer(readonly=True, description="ID do aluno"),
    "nome": fields.String(required=True, description="Nome do aluno"),
    "idade": fields.Integer(required=True, description="Idade"),
    "data_nascimento": fields.String(required=True, description="Data de nascimento (YYYY-MM-DD)"),
    "turma_id": fields.Integer(description="ID da turma associada")
})

# 🔹 Modelo detalhado (Aluno + Turma + Professor)
aluno_detalhado_model = api_temp.model("AlunoDetalhado", {
    "aluno": fields.Nested(aluno_model),
    "turma": fields.Nested(turma_model, skip_none=True)
})
