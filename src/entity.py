from abc import ABC, abstractmethod
from coordinate import Coordinate


class Entity(ABC):
    def __init__(self, position: Coordinate):
        self.position = position

    @abstractmethod
    def get_symbol(self) -> str: ...

    def blocks_movement(self) -> bool:
        return False
