from typing import Literal
from pydantic import BaseModel


class SetConfigRequest(BaseModel):
    storage: Literal["memory", "file"]
    botMode: bool = False