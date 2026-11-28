from entity import Entity
class Obstacle(Entity):

    def get_symbol(self) -> str:
        return "X"
    def blocks_movement(self) -> bool:
        return True
