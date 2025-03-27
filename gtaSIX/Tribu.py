from agent import Agent
from random import *
from bibAll import *
from Humain import *

class Tribu:
    def __init__(self,Humain):
        self.level = 0
        self.humains=[Humain]
        self.x = Humain.x
        self.y = Humain.y

    def absorbe(self,Tribu):
        for h in Tribu.humains:
            self.humains.append(h)

    def step(self):
        for h in self.humains:
            h.step()
        match self.level:
            case 0:
                self.x = self.humains[0].x
                self.y = self.humains[0].y



    