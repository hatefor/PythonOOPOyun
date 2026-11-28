class Coordinate:
    
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if isinstance(other, Coordinate):
            return self.x == other.x and self.y == other.y
        return False    
    

    def get_x(self):
        return self.x

    def get_y(self):
        return self.y