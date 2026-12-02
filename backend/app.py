
import os

from flask import Flask, jsonify
from flask_cors import CORS
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from sqlalchemy import text

load_dotenv()

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

CORS(app, origins=["http://localhost:5173"])

db = SQLAlchemy()
db.init_app(app)

migrate = Migrate(app, db)


@app.route("/api/status", methods=["GET"])
def status():
    return jsonify({
        "projeto": "EcoWorld",
        "status": "online",
        "mensagem": "Backend funcionando!"
    })


@app.route("/api/db-status", methods=["GET"])
def db_status():
    try:
        with db.engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return jsonify({
            "database": "conectado",
            "mensagem": "Conexão com PostgreSQL funcionando!"
        })

    except Exception as error:
        app.logger.exception("Erro ao conectar ao banco")
        return jsonify({
            "database": "erro",
            "mensagem": "Não foi possível conectar ao banco."
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
