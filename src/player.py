from entity import Entity
from coordinate import Coordinate

class Player(Entity):
    def __init__(self, position: Coordinate):
        super().__init__(position)

    def get_symbol(self) -> str:
        return "P"
    
    def move(self, kordinat: Coordinate):
        self.position = kordinat
   
    


