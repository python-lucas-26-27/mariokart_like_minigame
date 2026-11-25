# Kart-Engine v2.3

from abc import ABC, abstractmethod


class Block(ABC):
    """Classe abstraite des blocs du circuit."""

    @abstractmethod
    def get_type(self) -> str:
        """Retourne le type du bloc."""
        pass


class Checkpoint(Block):
    """Point de passage identifié du circuit."""

    def __init__(self, checkpoint_id: int):
        self.checkpoint_id = checkpoint_id

    def get_type(self) -> str:
        return "checkpoint"


class FinishLine(Block):
    """Ligne de départ et d'arrivée."""

    def get_type(self) -> str:
        return "finish"


class Spawn(Block):
    """Position de départ d'un joueur."""

    def __init__(self, player_id: int, angle: float = 0.0):
        self.player_id = player_id
        self.angle = angle

    def get_type(self) -> str:
        return "spawn"


class Boost(Block):
    """Bloc permettant d'augmenter la vitesse."""

    def __init__(self, multiplier: float = 1.5):
        self.multiplier = multiplier

    def get_type(self) -> str:
        return "boost"