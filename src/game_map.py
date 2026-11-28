from coordinate import Coordinate
from player import Player
from obstacle import Obstacle

class Map:
    EMPTY = "0"

    def __init__(self, width: int, height: int, player: Player, obstacles: list[Obstacle]):
        self.width = width
        self.height = height
        self.player = player
        self.obstacles = obstacles

    def in_bounds(self, pos: Coordinate) -> bool: # harita içersindemi kontrol ediyor
        return 0 <= pos.x < self.width and 0 <= pos.y < self.height

    def is_blocked(self, pos: Coordinate) -> bool: #blocklanıyormu kontrol ediyor
        return any(o.position == pos and o.blocks_movement() for o in self.obstacles)

    def try_move_player(self, dx: int, dy: int) -> bool: #Oyuncuyu oluştur, hareket etme kontrolü
        target = self.player.position.offset(dx, dy)
        if not self.in_bounds(target) or self.is_blocked(target):
            return False          
        self.player.move_to(target)
        return True

    def render(self) -> str: #renderlama, haritayı ve içindeki objeleri ekrana basar.
        grid = [[self.EMPTY] * self.width for _ in range(self.height)]
        for o in self.obstacles:
            grid[o.position.y][o.position.x] = o.get_symbol()
        p = self.player.position
        grid[p.y][p.x] = self.player.get_symbol()
        return "\n".join(" ".join(row) for row in grid)
