"""Color names and their hex values."""

from typing import List

# General colors
BACKGROUND_COLOR = "#000000"
FOREGROUND_COLOR = "#FFFFFF"
LAYOUT_BORDER_COLOR = "#F5F5DC"
PRESS_BACK_COLOR = "#FFFFFF"

# Player colors
FATIGUE_COLOR = "#A52A2A"

# Cell colors
WALL_COLOR = "#708090"
NOT_IN_SIGHT = "#333333"
INACTIVE_COLOR = "#FFFFFF"
ACTIVE_COLOR = "#FFFF00"
FOCUSED_COLOR = "#808080"

# Furniture colors
DOORS = "#FF0000"
CHESTS = "#A52A2A"
STONE_CHERT = "#4682b4"
STONE_JASPER = "#E9967A"
STONE_CHALCEDONY = "#87CEEB"
STONE_QUARTZ = "#DAA520"
STONE_OBSIDIAN = "#242124"
WOODY_BROWN = "#8B4513"

# Inventory colors
INVENTORY_BORDER_COLOR = "#FFFFFF"
INVENTORY_TEXT_COLOR = "#5a7f72"
INVENTORY_ITEM_HOVER_BG = "#2F4F4F"
INVENTORY_ITEM_HOVER_FG = "#FFFFFF"
INVENTORY_ITEM_FG = "#FFFFFF"
INVENTORY_BK_COLOR = "#191970"
INVENTORY_ICON_COLOR = "#FFFFFF"


class ColorPalette:
    def __init__(self, *palette: str):
        self.palette = palette

    def for_value(self, value: int):
        ncolors = len(self.palette) - 1
        percent = round(value * ncolors / 100, 0)
        index = int(min(ncolors, max(0, percent)))
        return self.palette[index]


# PALETTES
HP_COLORS = ColorPalette(
    "darkest red", "darker red", "dark red", "red", "orange", "dark green", "green"
)
WATER_COLORS = ColorPalette("dark azure", "azure", "light azure")
FOOD_COLORS = ColorPalette("darkest amber", "darker amber", "dark amber", "amber")
FLOOR_COLORS = ColorPalette(
    "gray",
    "dark gray",
    "darker gray",
    "darkest gray",
    "darkest yellow",
    "darker yellow",
)


def get_bright_range(color_value: str) -> ColorPalette:
    return ColorPalette(
        "darkest " + color_value,
        "darker " + color_value,
        "dark " + color_value,
        color_value,
        "light " + color_value,
        "lighter " + color_value,
        "lightest " + color_value,
    )
