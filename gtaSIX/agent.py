from abc import ABC,abstractmethod
from world import World

class Agent(ABC): #Basic Agent Class
    def __init__(self,x,y,w,type): #position x,y world w
        super().__init__()
        self.x=x
        self.y=y
        self.alive=True
        self.w : World=w
        self.type=type
    @abstractmethod
    def step(self):
        pass