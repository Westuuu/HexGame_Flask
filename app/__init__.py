from typing import Literal

from flask import Flask, jsonify
from util.FileStorageRespository import FileStorageRepository
from util.GameService import GameService

from app.storage.memoryRepository import MemoryRepository


def init_app(storageType: Literal["memory", "file"] = "file", saveDir: str = "savedGames"):
    app = Flask(__name__)
    from app.schemas.configSchemas import SetConfigRequest 

    storage = _buildStorage(storageType, saveDir)
    app.config["gameService"] = GameService(storage)
    app.config["appConfig"] = SetConfigRequest(storage=storageType)

    from app.routes.games import gamesBp
    from app.routes.moves import movesBp
    from app.routes.config import configBp

    app.register_blueprint(gamesBp)
    app.register_blueprint(movesBp)
    app.register_blueprint(configBp)

    @app.errorhandler(ValueError)
    def handle_value_error(e):
        return jsonify({"error": str(e)}), 400

    return app


def _buildStorage(storageType: str, saveDir: str):
    if storageType == "file":
        return FileStorageRepository(saveDir)
    return MemoryRepository()
