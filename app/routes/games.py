from flask import current_app, Blueprint, request, jsonify

from app.schemas.gameSchemas import CreateGameRequest

gamesBp = Blueprint("games", __name__, url_prefix="/games")


def _service():
    return current_app.config["gameService"]


@gamesBp.post("")
def createGame():
    body = CreateGameRequest.model_validate(request.get_json())

    state = _service().createGame(boardSize=body.boardSize, players=body.players)
    return jsonify(state.model_dump()), 201


@gamesBp.get("")
def listGames():
    games = _service().storage.listGames()
    return jsonify([g.model_dump() for g in games]), 200


@gamesBp.get("/<gameId>")
def getGame(gameId: str):
    state = _service().storage.loadState(gameId)
    if state is None:
        return jsonify({"message": "Game not found"}), 404
    return jsonify(state.model_dump()), 200


@gamesBp.delete("/<gameId>")
def deleteGame(gameId: str):
    deleted = _service().deleteGame(gameId)
    if not deleted:
        return jsonify({"message": "Game not found"}), 404
    return "", 204
