import unittest
from goldminer.world import World
from goldminer.tiles.tileset import Tileset


class TestWorld(unittest.TestCase):
    def setUp(self):
        self.world = World(Tileset(100, 100))



if __name__ == "__main__":
    unittest.main()
