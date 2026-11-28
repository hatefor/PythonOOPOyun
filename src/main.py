from coordinate import Coordinate
from player import Player
from obstacle import Obstacle
from game_map import Map
from game import Game

player = Player(Coordinate(0, 0))
obstacles = [
    Obstacle(Coordinate(4, 1)),
    Obstacle(Coordinate(4, 2)),
    Obstacle(Coordinate(2, 3)),
]
Game(Map(10, 10, player, obstacles)).run()
