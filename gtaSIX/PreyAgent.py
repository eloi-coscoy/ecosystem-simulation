from agent import Agent
from random import *

class PreyAgent(Agent):
    def __init__(self,x,y,w):
        super().__init__(x,y,w,1)
        self.p_repr=0.2
        self.p_dep=0.80
        self.dir=0
        self.w.agentMap[x][y]=1
        self.vision = [[(0,-1),(0,-2),(1,-1),(1,-2),(-1,-1),(-1,-2)],[(-1,1),(-1,0)],[(1,0),(1,1)]]


    def move(self):
        self.w.agentMap[self.x][self.y]=0
        match self.dir:
            case 0:
                self.y=max(self.y-1,0)
            case 1:
                self.x=min(self.x+1,self.w.dx-1)
            case 2:
                self.y=min(self.y+1,self.w.dy-1)
            case 3:
                self.x=max(self.x-1,0)
        self.w.agentMap[self.x][self.y]=1


    def fuite(self):
        print("Avant : ",self.dir)
        for (x,y) in self.vision[0]:
            if self.w.agentMap[max(min(x+self.x,self.w.dx-1),0)][max(min(y+self.y,self.w.dy-1),0)] == 2:
                self.dir = 2 #south
                return
        for (x,y) in self.vision[1]:
            if self.w.agentMap[max(min(x+self.x,self.w.dx-1),0)][max(min(y+self.y,self.w.dy-1),0)] == 2:
                self.dir = 1 #east
                return
        for (x,y) in self.vision[2]:
            if self.w.agentMap[max(min(x+self.x,self.w.dx-1),0)][max(min(y+self.y,self.w.dy-1),0)] == 2:
                self.dir = 3 #west
                return
        self.dir = (int)(random()*4)

    def repr(self):
        if random() < self.p_repr :
            return

    def step(self):
        if(not self.alive):
           return
        
        self.repr()

        if random() < self.p_dep:
            return

        self.fuite()
        print("Après : ",self.dir)

        self.move()
        