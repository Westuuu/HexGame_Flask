from pydantic import BaseModel


class MakeMoveRequest(BaseModel):
    playerId: int
    x: int
    y: int
