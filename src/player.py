from entity import Entity
from coordinate import Coordinate


class Player(Entity):
    def __init__(self, position):
        super().__init__(position)

    def get_symbol(self):
        return "."
    def move(self,target):
        self.position = target