import os

import requests
from flask import Flask, render_template, jsonify

def create_app():

    app = Flask(__name__)

    BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:5000")

    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/healthz")
    def health():
        return {"message": "Flask Frontend is running"}

    @app.route("/api/users")
    def get_users():
        try:
            resp = requests.get(f"{BACKEND_URL}/users/")
            return jsonify(resp.json())
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    return app

app = create_app()
if __name__ == "__main__":
    app.run(debug=True, port=5001)
