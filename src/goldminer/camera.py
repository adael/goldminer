from goldminer.geom import Rect
from goldminer.geom import Vector


class Camera:
    def __init__(self, width: int, height: int, map_width: int, map_height: int):
        if map_width is None:
            map_width = width

        if map_height is None:
            map_height = height

        self.rect = Rect(0, 0, width, height)
        self.map_width = map_width
        self.map_height = map_height
        self.offset_x = 0
        self.offset_y = 0

    def set_offset(self, x, y):
        self.offset_x = x
        self.offset_y = y

    def update(self, position: Vector):
        # coordinates so that the target is at the center of the screen
        x = int(position.x - self.rect.w / 2)
        y = int(position.y - self.rect.h / 2)

        # make sure the camera doesn't see outside the map
        x = max(0, min(self.map_width - self.rect.width + 1, x))
        y = max(0, min(self.map_height - self.rect.height + 1, y))

        # center the camera if the map is smaller than the viewport
        if self.map_width < self.rect.width:
            self.offset_x = int(round((self.rect.width - self.map_width) / 2, 2))

        if self.map_height < self.rect.height:
            self.offset_y = int(round((self.rect.height - self.map_height) / 2, 2))

        self.rect.set_position(x, y)

    def map_to_camera(self, x, y):
        x += self.offset_x
        y += self.offset_y
        return x - self.rect.x, y - self.rect.y

    def camera_to_map(self, x, y):
        x -= self.offset_x
        y -= self.offset_y
        return x + self.rect.x, y + self.rect.y
