from agent import Agent
from random import *

class PredatorAgent(Agent):
    def __init__(self,x,y,w):
        super().__init__(x,y,w,2)
        self.p_repr=0.2
        self.faim = 100
        self.p_dep=0.80
        self.dir=0
        self.w.agentMap[x][y]=2
        self.vision = [(0,-1),(0,-2),(0,-3),(0,-4),(1,-2),(1,-3),(1,-4),(-1,-2),(-1,-3),(-1,-4)]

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
        if self.w.agentMap[self.x][self.y] == 1:
            self.manger()
        else: 
            self.faim -= 5
        self.w.agentMap[self.x][self.y] = 2
        

    def manger(self):
        for prey in self.w.preyList:
            if prey.x == self.x and prey.y == self.y:
                prey.alive = False
        self.faim = min(self.faim+50,100)
    
    def starve(self):
        if self.faim <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0
    
    def chose_dir(self):
        if self.w.agentMap[self.x][max(self.y-1,0)]==1:
            self.dir=0
        elif self.w.agentMap[min(self.x+1,self.w.dx-1)][self.y]==1:
            self.dir=1
        elif self.w.agentMap[max(self.x-1,0)][self.y]==1:
            self.dir=2
        elif  self.w.agentMap[self.x][min(self.y+1,self.w.dy-1)]==1:
            self.dir=3
        else:
            self.dir=(int)(random()*4)


    def repr(self):
        if random() < self.p_repr :
            return

    def step(self):
        if(not self.alive):
           return
        
        self.repr()

        if random() < self.p_dep:
            return
        self.chose_dir()
        self.move()
        self.starve()
        