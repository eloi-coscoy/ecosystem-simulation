from agent import Agent
from random import *
from bibAll import *

class Humain(Agent): #AgentID = 3
    def __init__(self):
        self.tribu = 0
        self.faim = 100
        self.role = 0
        
    def starve(self):
        if self.faim <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0
    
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
        elif self.w.agentMap[self.x][self.y] == 2:
            self.chasser()
        if not self.alive:
            return
        self.w.agentMap[self.x][self.y] = 3

    def manger(self):
        for prey in self.w.preyList:
            if prey.x == self.x and prey.y == self.y:
                prey.alive = False
        self.faim = min(self.faim+50,100)
    
    def chasser(self):
        for pred in self.w.predList:
            if pred.x == self.x and pred.y == self.y:
                if min(self.force,pred.force)/max(self.force,pred.force) <= random():
                    if self.force >= pred.force:
                        pred.alive = False
                        self.faim = min(self.faim+50,100)
                    else:
                        self.alive = False
                        pred.faim = min(self.faim+25,100)


    
    def step(self):
        if(not self.alive):
           return
        
        