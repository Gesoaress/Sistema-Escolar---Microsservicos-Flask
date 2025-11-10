from flask_restx import Namespace, Resource

ns = Namespace("health", description="Healthcheck")

@ns.route("")
class Health(Resource):
    def get(self):
        return {"status": "healthy"}
