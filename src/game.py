from game_map import Map

DIRECTIONS = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}


class Game:
    def __init__(self, game_map: Map):
        self.map = game_map

    def run(self) -> None:
        while True:
            print(self.map.render())
            key = input("Move (w/a/s/d, q to quit): ").strip().lower()
            if key == "q":
                break

            if key in DIRECTIONS and not self.map.try_move_player(*DIRECTIONS[key]):
                print("Bonk! You can't go there.")
