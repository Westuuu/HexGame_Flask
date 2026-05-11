from flask import Blueprint, jsonify, current_app, request

from app.schemas.configSchemas import SetConfigRequest

configBp = Blueprint("config", __name__, url_prefix="/config")


@configBp.get("")
def getConfig():
    return jsonify(current_app.config["appConfig"].model_dump()), 200


@configBp.put("")
def setConfig():
    body = SetConfigRequest.model_validate(request.get_json())
    saveDir = current_app.config.get("saveDir", "savedGames")
    current_app.config["storageType"] = body.storage
    current_app.config["botMode"] = body.botMode

    from app import _buildStorage
    from util.GameService import GameService
    storage = _buildStorage(body.storage, saveDir)
    current_app.config["gameService"] = GameService(storage)

    return jsonify({"message": "Config updated"}), 200
