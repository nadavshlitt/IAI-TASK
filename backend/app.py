import os

from flask import Flask
from flask_restx import Api
from flask_cors import CORS
from routes.users import users_bp
from routes.users_api import  users_ns
def create_app():
    app = Flask(__name__)

    frontend_origin = os.getenv("FRONTEND_URL", "http://127.0.0.1:5001")
    CORS(app, origins=[frontend_origin])

    api = Api(app, version="1.0", title="Users API", doc="/docs")

    # Register Blueprint for real routes
    app.register_blueprint(users_bp, url_prefix="/users")

    # Register Namespace for Swagger
    api.add_namespace(users_ns, path="/users")

    @app.route("/healthz")
    def home():
        return {"message": "Flask API is running"}

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
