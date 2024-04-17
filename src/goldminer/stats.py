"""Stat class for Gold Miner game."""


class BaseStat:
    """Stat class for Gold Miner game."""

    def __init__(self, label, value, max_value=None):
        if max_value is None:
            max_value = value

        self.label = label
        self._value = value
        self.max_value = max_value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, value):
        self._value = min(self.max_value, max(0, value))

    @property
    def percent(self):
        return int(round(self._value * 100 / self.max_value, 0))

    def size_for(self, width):
        return int(self.percent * width / 100)


class HealthStat(BaseStat):
    """Health stat class for Gold Miner game."""

    def __init__(self, value):
        super().__init__("Health:", value, 10)


class HydrationStat(BaseStat):
    """Hydration stat class for Gold Miner game."""

    def __init__(self, value):
        super().__init__("Hydration:", value, 10)


class FeedingStat(BaseStat):
    """Feeding stat class for Gold Miner game."""

    def __init__(self, value):
        super().__init__("Feeding:", value, 10)


class FatigueStat(BaseStat):
    """Fatigue stat class for Gold Miner game."""

    def __init__(self, value):
        super().__init__("Fatigue:", value, 10)
