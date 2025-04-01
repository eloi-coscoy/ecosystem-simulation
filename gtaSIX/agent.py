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
        self.strength=60
        self.swiftness=60
        self.hotres=60
        self.coldres=60
        self.hungres=60
    def __init__(self,x,y,w,type,stre,swi,hot,cold,hung): #position x,y world w
        super().__init__()
        self.x=x
        self.y=y
        self.alive=True
        self.w : World=w
        self.type=type
        self.strength=stre
        self.swiftness=swi
        self.hotres=hot
        self.coldres=cold
        self.hungres=hung

    def __init__(self,x,y,parent):
        stre=max(0, min(parent.strength+randint(-5,5), 100))
        swi=max(0, min(parent.swiftness+randint(-5,5), 100))
        hotr=max(0, min(parent.hotres+randint(-5,5), 100))
        coldr=max(0, min(parent.coldres+randint(-5,5), 100))
        hungr=max(0, min(parent.hungres+randint(-5,5), 100))

        self=Agent(x,y,parent.w,parent.type,stre,swi,hotr,coldr,hungr)

    @abstractmethod
    def step(self):
        pass