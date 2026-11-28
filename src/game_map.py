from coordinate import Coordinate
from player import Player
from obstacle import Obstacle


class Map:
    EMPTY = "0"

    def __init__(
        self, width: int, height: int, player: Player, obstacles: list[Obstacle]
    ):
        self.width = width
        self.height = height
        self.player = player
        self.obstacles = obstacles  # obstacle listesi

    def in_bounds(self, pos: Coordinate) -> bool:  # harita içersindemi kontrol ediyor
        return 0 <= pos.x < self.width and 0 <= pos.y < self.height

    def is_blocked(self, pos: Coordinate) -> bool:  # blocklanıyormu kontrol edicek

        # obstacles listesi içinden verilen kordinatta obje varmı kontrol etsin, yoksa  false returnlesin

        return True

    def try_move_player(
        self, dx: int, dy: int
    ) -> bool:  # Oyuncuyu, hareket etme kontrolü
        target = self.player.position.offset(
            dx, dy
        )  # Offset ile verilen gidilmek istenen pozisyon

        if (
            target.x >= self.width
            or target.y >= self.height
            or target.y < 0
            or target.x < 0
        ):
            return False
        for o in self.obstacles:
            if o.position == target:
                return False
        print(f" Target position  : {target}")
        self.player.position = target
        return True  # engellemeyi siz ekliyeceksiniz

    def render(self) -> str:  # renderlama, haritayı ve içindeki objeleri ekrana basar.
        grid = [[self.EMPTY] * self.width for _ in range(self.height)]
        for o in self.obstacles:
            grid[o.position.y][o.position.x] = o.get_symbol()
        p = self.player.position
        grid[p.y][p.x] = self.player.get_symbol()
        return "\n".join(" ".join(row) for row in grid)
