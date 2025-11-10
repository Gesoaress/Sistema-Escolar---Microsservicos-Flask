import requests

GERENCIAMENTO_URL = "http://svc-gerenciamento:5000"

def obter_turma(turma_id):
    """Consulta uma turma no serviço de gerenciamento"""
    try:
        resp = requests.get(f"{GERENCIAMENTO_URL}/turmas/{turma_id}")
        if resp.status_code == 200:
            return resp.json()
        return None
    except Exception as e:
        print(f"Erro ao consultar turma: {e}")
        return None

def obter_professor(prof_id):
    """Consulta um professor no serviço de gerenciamento"""
    try:
        resp = requests.get(f"{GERENCIAMENTO_URL}/professores/{prof_id}")
        if resp.status_code == 200:
            return resp.json()
        return None
    except Exception as e:
        print(f"Erro ao consultar professor: {e}")
        return None

def obter_aluno(aluno_id):
    """Consulta um aluno no serviço de gerenciamento"""
    try:
        resp = requests.get(f"{GERENCIAMENTO_URL}/alunos/{aluno_id}")
        if resp.status_code == 200:
            return resp.json()
        return None
    except Exception as e:
        print(f"Erro ao consultar aluno: {e}")
        return None
