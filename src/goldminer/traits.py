import random
from goldminer import texts
from goldminer.actor import Actor


class HasHistory:
    def __init__(self, owner: Actor):
        self.owner = owner

    def write(self, text, color):
        self.owner.world.history.write(text, color)

    def write_self(self, owner, verb, text):
        self.owner.world.history.write_self(owner, verb, text)


class CanThink:
    def __init__(self, owner: Actor):
        self.owner = owner
        self.confused = False

    def can_think(self):
        return not self.confused

    def thinks(self, text, probability=1.0):
        if self.can_think() and random.random() <= probability:
            self.owner.has_history.write(text, self.owner.color)


class CanSee:
    def __init__(self, owner: Actor):
        self.owner = owner
        self.blind = False

    def can_see(self):
        return not self.blind

    def sees(self, text):
        if self.can_see():
            self.owner.has_history.write_self(self.owner, "see", text)


class CanEar:
    def __init__(self, owner: Actor):
        self.owner = owner
        self.deaf = False

    def can_ear(self):
        return not self.deaf

    def ears(self, text):
        if self.can_ear():
            self.owner.has_history.write_self(self.owner, "hear", text)

    def listens(self, text):
        if self.can_ear():
            self.owner.has_history.write_self(self.owner, "listen", text)


class CanTalk:
    def __init__(self, owner: Actor):
        self.owner = owner
        self.mute = False

    def can_talk(self):
        return not self.mute

    def says(self, text, probability=1.0):
        if self.can_talk():
            if random.random() <= probability:
                self.owner.has_history.write_self(self.owner, "say", text)
                self.owner.world.actor_say(self.owner, text)
        else:
            self.owner.has_history.write_self(self.owner, texts.im_muted)


class CanFeel:
    def __init__(self, owner: Actor):
        self.owner = owner
        self.dead = False

    def feels(self, feeling):
        self.owner.has_history.write_self(self.owner, "feel", feeling)
