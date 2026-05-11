from flask import current_app, Blueprint, request, jsonify
from hexengine.hexEngine import HexEngine
from hexengine.model import MoveRequest, Move

from app.schemas.moveSchemas import MakeMoveRequest

movesBp = Blueprint("moves", __name__, url_prefix="/games")


def _service():
    return current_app.config["gameService"]


@movesBp.post("/<gameId>/moves")
def makeMove(gameId: str):
    body = MakeMoveRequest.model_validate(request.get_json())

    move = MoveRequest(
        gameId=gameId,
        move=Move(
            playerId=body.playerId,
            x=body.x,
            y=body.y
        ))
    state = _service().processMove(move)

    response = {"playerMove": state.model_dump(), "botMove": None}

    if current_app.config.get("botMode", False) and state.winner is None:
        bot_req = HexEngine.generateRandomMove(state)
        bot_state = _service().processMove(bot_req)
        response["botMove"] = bot_state.model_dump()

    return jsonify(response), 200
