from flask_restx import Namespace, Resource

ns = Namespace("health", description="Verifica o status do serviço")

@ns.route("/")
class HealthCheck(Resource):
    def get(self):
        return {"status": "online", "service": "atividades e notas"}
