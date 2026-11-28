from abc import ABC, abstractmethod
from Coordinate import Coordinate



class Entity(ABC):




    def __init__(self, x, y):
        self.position = Coordinate(x, y)

    @abstractmethod
    def symbol(self) -> str: ...
        

    def blocks_movement(self) -> bool:
        return False

   
    def update(self): ...
        

