from typing import Optional

from hexengine.model import GameState
from util.GameStateStorage import GameStateStorage


class MemoryRepository(GameStateStorage):
    def __init__(self):
        self._storage: dict[str, GameState] = {}

    def saveState(self, state: GameState) -> None:
        self._storage[state.gameId] = state

    def loadState(self, gameId: str) -> Optional[GameState]:
        return self._storage.get(gameId)

    def listGames(self) -> list[GameState]:
        return list(self._storage.values())

    def deleteGame(self, gameId: str) -> None:
        self._storage.pop(gameId, None)