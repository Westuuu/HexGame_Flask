from pydantic import BaseModel


class CreateGameRequest(BaseModel):
    boardSize: int = 11
    players: tuple[int, int] = (1, 2)