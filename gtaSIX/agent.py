from abc import ABC,abstractmethod
from world import World
from random import *

class Agent(ABC): #Basic Agent Class
    def __init__(self, x, y, w, type, strength=60, swiftness=60, hotres=60, coldres=60, hungres=60, parent=None):
        self.x = x
        self.y = y
        self.alive = True
        self.w = w  # Assuming World is defined elsewhere
        self.type = type

        if parent:
            # Initialize based on parent attributes
            self.strength = max(0, min(parent.strength + randint(-5, 5), 100))
            self.swiftness = max(0, min(parent.swiftness + randint(-5, 5), 100))
            self.hotres = max(0, min(parent.hotres + randint(-5, 5), 100))
            self.coldres = max(0, min(parent.coldres + randint(-5, 5), 100))
            self.hungres = max(0, min(parent.hungres + randint(-5, 5), 100))
        else:
            # Initialize with provided or default values
            self.strength = strength
            self.swiftness = swiftness
            self.hotres = hotres
            self.coldres = coldres
            self.hungres = hungres

    @abstractmethod
    def step(self):
        pass