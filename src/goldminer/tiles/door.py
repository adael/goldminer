from goldminer import colors


class Door:
    def __init__(self, color=colors.DOORS, closed=True, leave=False):
        self.color = color
        self.closed = closed
        self.leave = leave

    @property
    def char(self):
        return "+" if self.closed else "/"

    @property
    def opened(self):
        return not self.closed

    def open(self):
        self.closed = False

    def close(self):
        self.closed = True

