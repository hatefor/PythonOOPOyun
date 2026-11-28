class Coordinate:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def offset(self, dx: int, dy: int) -> "Coordinate":
        return Coordinate(self.x + dx, self.y + dy)

    def __eq__(self, other) -> bool: #eşit eşittir için karılaştırmayı obje objeye karşılaştırma değil, X, Y karşılaştırılıyor
        if isinstance(other, Coordinate):
            return self.x == other.x and self.y == other.y
        return False

    def __repr__(self) -> str: #objeyi değil, objenin içindeki değerleri yazdırmak için kullanılır.
        return f"Coordinate({self.x}, {self.y})"
