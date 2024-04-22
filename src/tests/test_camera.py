import unittest
from goldminer.camera import Camera
from goldminer.geom import Vector


class TestCamera(unittest.TestCase):
    def setUp(self):
        self.camera = Camera(800, 600, 1600, 1200)

    def test_initialization(self):
        self.assertEqual(self.camera.rect.w, 800)
        self.assertEqual(self.camera.rect.h, 600)
        self.assertEqual(self.camera.map_width, 1600)
        self.assertEqual(self.camera.map_height, 1200)
        self.assertEqual(self.camera.offset_x, 0)
        self.assertEqual(self.camera.offset_y, 0)

    def test_set_offset(self):
        self.camera.set_offset(100, 200)
        self.assertEqual(self.camera.offset_x, 100)
        self.assertEqual(self.camera.offset_y, 200)

    def test_update(self):
        self.camera.update(Vector(400, 300))
        self.assertEqual(self.camera.rect.x, 0)
        self.assertEqual(self.camera.rect.y, 0)

    def test_map_to_camera(self):
        self.camera.set_offset(50, 25)
        x, y = self.camera.map_to_camera(300, 400)
        self.assertEqual(x, 350)
        self.assertEqual(y, 425)

    def test_camera_to_map(self):
        self.camera.set_offset(50, 25)
        x, y = self.camera.camera_to_map(350, 425)
        self.assertEqual(x, 300)
        self.assertEqual(y, 400)


if __name__ == "__main__":
    unittest.main()
