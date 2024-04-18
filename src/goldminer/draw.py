"""Draw functions for the game."""

from typing import List, Tuple
from math import ceil
from bearlibterminal import terminal  # type: ignore
from goldminer import settings, texts, colors
from goldminer.actor import Actor
from goldminer.inventory import Inventory
from goldminer.history import History
from goldminer.geom import Rect
from goldminer.items import Item
from goldminer.tiles import Tile
from goldminer.util import chunks
from goldminer.camera import Camera
from goldminer.colors import ColorPalette
from goldminer.world import World


class Border:
    def __init__(
        self, top, bottom, left, right, top_left, top_right, bottom_left, bottom_right
    ):
        self.top = top
        self.bottom = bottom
        self.left = left
        self.right = right
        self.top_left = top_left
        self.top_right = top_right
        self.bottom_left = bottom_left
        self.bottom_right = bottom_right


color_stack: List[Tuple] = []

double_border = Border(
    top=0x2550,
    bottom=0x2550,
    left=0x2551,
    right=0x2551,
    top_left=0x2554,
    top_right=0x2557,
    bottom_left=0x255A,
    bottom_right=0x255D,
)

single_border = Border(
    top=0x2500,
    bottom=0x2500,
    left=0x2502,
    right=0x2502,
    top_left=0x250C,
    top_right=0x2510,
    bottom_left=0x2514,
    bottom_right=0x2518,
)


def push_colors():
    color_stack.append(
        (terminal.state(terminal.TK_COLOR), terminal.state(terminal.TK_BKCOLOR))
    )


def pop_colors():
    (fg, bg) = color_stack.pop()
    terminal.color(fg)
    terminal.bkcolor(bg)


def draw_double_line(x, y, width):
    draw_line(x, y, width, "[U+2550]")


def draw_line(x, y, width, code="[U+2500]"):
    terminal.print_(x, y, code * width)


def draw_progress_label(x, y, label, value, max_value, color):
    label += f" [color={color}]{value}[color=white]/{max_value}"
    terminal.print_(x, y, label)


def draw_progress(x, y, width, percent, color, bkcolor="dark gray"):
    fill_width = int(percent * width / 100)
    terminal.print_(x, y, f"[bkcolor={bkcolor}]" + (" " * width))
    terminal.print_(x, y, f"[bkcolor={color}]" + (" " * fill_width))


def draw_rect(rect_, border=double_border):
    draw_box(rect_.left, rect_.top, rect_.right - 1, rect_.bottom - 1, border)


def draw_box(x1, y1, x2, y2, border=double_border):
    for cx in range(x1, x2):
        terminal.put(cx, y1, border.top)
        terminal.put(cx, y2, border.bottom)

    for cy in range(y1, y2):
        terminal.put(x1, cy, border.left)
        terminal.put(x2, cy, border.right)

    terminal.put(x1, y1, border.top_left)
    terminal.put(x2, y1, border.top_right)
    terminal.put(x2, y2, border.bottom_right)
    terminal.put(x1, y2, border.bottom_left)


def draw_corners(x1, y1, x2, y2, border=single_border):
    terminal.put(x1, y1, border.top_left)
    terminal.put(x2, y1, border.top_right)
    terminal.put(x2, y2, border.bottom_right)
    terminal.put(x1, y2, border.bottom_left)


def draw_window(rect_, caption, color="white", bkcolor="black"):
    push_colors()
    terminal.color(color)
    terminal.bkcolor(bkcolor)
    terminal.clear_area(rect_.x, rect_.y, rect_.width, rect_.height)
    draw_line(rect_.x + 1, rect_.y + 2, rect_.width - 2, "[U+2594]")
    draw_rect(rect_)
    terminal.print_(rect_.center_x, rect_.y + 1, "[align=center]" + caption)
    pop_colors()


def draw_select_box(control, x, y):
    padding_left = 2
    w, _ = calculate_select_box_dimension(control)
    w += padding_left

    index = 0
    py = 0
    for item in control.items:
        color = colors.ACTIVE_COLOR
        if item.active and control.item_focused_index == index:
            color = colors.FOCUSED_COLOR
        elif not item.active:
            color = colors.INACTIVE_COLOR

        box = f"[bbox={w - padding_left}]"
        (_, height) = terminal.measure(box + item.label)
        terminal.color(color)
        terminal.print_(x + 2, y + py, box + item.label)
        if index == control.item_focused_index:
            terminal.color(color)
            terminal.put(x, y + py, ">")

        py += height
        index += 1


def calculate_select_box_dimension(ctrl):
    w, h = 3, 3

    for item in ctrl.items:
        w = max(len(item.label), w)

    for item in ctrl.items:
        box = f"[bbox={w}]"
        (_, m) = terminal.measure(box + item.label)
        h = max(m, h)

    return w, h


# GenerateWorldState
def draw_generate_world():
    terminal.color(colors.BACKGROUND_COLOR)
    terminal.bkcolor(colors.FOREGROUND_COLOR)
    terminal.clear()

    terminal.print_(10, 10, "Generating world...")


# PlayingState


def draw_game_layout():
    terminal.color(colors.LAYOUT_BORDER_COLOR)
    draw_rect(settings.SCREEN_RECT)
    draw_rect(settings.MAP_WINDOW_RECT)
    draw_rect(settings.GUI_RECT)
    draw_rect(settings.STATUS_RECT)


def draw_world(world: World):
    terminal.clear()
    draw_game_layout()
    draw_world_map(world.camera, world.world_map)
    draw_world_actors(world.camera, world.actors)
    draw_world_player(world.camera, world.player)
    draw_actor_stats(world.player)
    draw_history(world.history)
    world.history.trim()
    terminal.refresh()


def draw_world_map(camera, world_map):
    for x, y in settings.MAP_RECT:
        px, py = camera.camera_to_map(x, y)
        if world_map.inside_map(px, py):
            draw_tile(world_map.tile(px, py), x, y)


def draw_world_actors(camera, actors):
    for actor in actors:
        x, y = camera.map_to_camera(actor.x, actor.y)
        draw_actor(actor, x, y)


def draw_world_player(camera: Camera, player: Actor):
    x, y = camera.map_to_camera(player.position.x, player.position.y)
    draw_player(player, x, y)
    if player.orientation:
        push_colors()
        (px, py) = camera.map_to_camera(*player.looking_position())
        terminal.color(terminal.pick_color(px, py))
        terminal.bkcolor("#222222")
        terminal.put(px, py, terminal.pick(px, py))
        pop_colors()


def draw_tile(tile: Tile, x, y):
    if not tile.explored:
        return

    draw_char(x, y, tile.char, tile.color if tile.in_sight else colors.NOT_IN_SIGHT)


def draw_actor(actor, x, y):
    draw_entity(actor, x, y)


def draw_player(player: Actor, x, y):
    draw_entity(player, x, y)


def draw_chest(chest, x, y):
    draw_entity(chest, x, y)


def draw_entity(entity, x, y):
    draw_char(x, y, entity.char, entity.color)


def draw_char(x, y, char, color):
    terminal.color(color)
    terminal.put(x, y, char)


def draw_actor_stats(actor):
    r = settings.GUI_RECT
    terminal.color("azure")

    draw_rect(r)

    x = r.left + 2
    y = r.top + 2
    width = r.width - 4

    draw_gui_stat(actor.fighter.hp, x, y, width, colors.HP_COLORS)

    y += 3
    draw_gui_stat(actor.fighter.water, x, y, width, colors.WATER_COLORS)

    y += 3
    draw_gui_stat(actor.fighter.food, x, y, width, colors.FOOD_COLORS)

    y += 3
    draw_gui_stat(
        actor.fighter.fatigue,
        x,
        y,
        width,
        colors.get_bright_range(colors.FATIGUE_COLOR),
    )

    y += 3
    terminal.print_(x, y, f"Position: {actor.x}x{actor.y}")

    y += 4
    terminal.color("#AA6939")
    terminal.print_(x, y, "Inventory:")
    draw_double_line(x, y + 1, width)
    draw_mini_inventory(actor.inventory, x, y + 3, width)


def draw_gui_stat(stat, x, y, width, palette: ColorPalette, bkcolor="dark gray"):
    color = palette.for_value(stat.percent)
    draw_progress_label(
        x, y, stat.label, int(round(stat.value, 0)), stat.max_value, color
    )
    draw_progress(x, y + 1, width, stat.percent, color, bkcolor)


def draw_mini_inventory(inventory: Inventory, x: int, y: int, width: int):
    """
    It draws the in-game mini-inventory
    """
    items = [f"[color={item.color}]{item.char} [/color]" for item in inventory.items]

    while len(items) < inventory.capacity:
        items.append("[color=#404040]- [/color]")

    lines = chunks(items, ceil(width / 2))

    for line_items in lines:
        terminal.print_(x, y, f"[bbox={width}]" + "".join(line_items))
        y += 1


def draw_history(history: History):
    r = settings.STATUS_RECT
    x, y = r.x + 1, r.bottom - 2
    color = "white"
    for msgtime, msg in reversed(history.messages):
        if y <= r.y:
            return
        timefmt = msgtime.strftime("%H:%M:%S")
        s = f"{timefmt} [color={color}][bbox={r.width}]{msg}"
        terminal.print_(x, y, s)
        (_, mh) = terminal.measure(s)
        y -= mh
        color = "dark gray"


# MenuState
def draw_menu_state(lst):
    terminal.clear()
    caption = ".*{Gold Miner}*."
    terminal.color("yellow")
    terminal.print_(10, 10, caption)
    draw_double_line(10, 11, len(caption))
    draw_select_box(lst, 10, 13)
    terminal.refresh()


def draw_menu_option_state(lst):
    terminal.clear_area(30, 14, 60, 30)
    terminal.color("yellow")
    terminal.print_(30, 14, "Screen size")
    draw_double_line(30, 15, len("Screen size"))
    draw_select_box(lst, 30, 16)
    terminal.refresh()


def draw_inventory_window(inventory: Inventory, selected_index):
    draw_window(
        settings.GUI_RECT,
        "Inventory window",
        colors.INVENTORY_ITEM_HOVER_BG,
        colors.INVENTORY_BK_COLOR,
    )

    if inventory.is_empty():
        inner_width = settings.GUI_RECT.width - 2

        px = settings.GUI_RECT.x + 4
        py = settings.GUI_RECT.y + 4
        msg = texts.pick(texts.inventory_is_empty)

        terminal.print_(
            px, py, f"[bbox={inner_width}][color={colors.INVENTORY_TEXT_COLOR}]{msg}"
        )
        py = py + 2
        terminal.print_(
            px,
            py,
            f"[bbox={inner_width}][color={colors.PRESS_BACK_COLOR}]<< {texts.press_back}",
        )
    else:
        draw_inventory_state_items(inventory.items, selected_index)

    terminal.refresh()


# Inventory state
def draw_inventory_state_items(items, selected_index):
    line_x = settings.GUI_RECT.x + 1
    line_y = settings.GUI_RECT.y + 3
    line_w = settings.GUI_RECT.width - 3
    item_w = 2
    item_h = 3

    index = 0
    for item in items:
        text_x = line_x + 4
        text_y = line_y + 1

        if index == selected_index:
            item_bg = colors.INVENTORY_ITEM_HOVER_BG
            item_fg = colors.INVENTORY_ITEM_HOVER_FG
        else:
            item_bg = colors.INVENTORY_BK_COLOR
            item_fg = colors.INVENTORY_ITEM_FG

        label = f"[bbox={line_w}][color=white] {item.description}[/color]"
        _, mh = terminal.measure(label)
        cy = mh

        # draw icon
        terminal.bkcolor(colors.INVENTORY_BK_COLOR)
        terminal.color(colors.INVENTORY_ICON_COLOR)
        draw_corners(line_x, line_y, line_x + item_w, line_y + item_w)
        terminal.color(item.color)
        terminal.put(line_x + 1, line_y + 1, item.char)

        # draw highlight
        terminal.bkcolor(item_bg)
        terminal.clear_area(text_x, line_y, line_w - 4, item_h)

        # draw text
        terminal.print_(text_x, text_y, label)

        # restore background color
        terminal.bkcolor(colors.BACKGROUND_COLOR)

        # calculations
        line_y += max(3, cy + 1)
        index += 1


def draw_view_item_window(lst, item: Item):
    rect = Rect.from_rect(settings.GUI_RECT)
    draw_window(
        rect, item.description, colors.INVENTORY_BORDER_COLOR, colors.INVENTORY_BK_COLOR
    )
    terminal.bkcolor(colors.INVENTORY_BK_COLOR)
    draw_select_box(lst, rect.x + 1, rect.y + 3)
    terminal.refresh()
