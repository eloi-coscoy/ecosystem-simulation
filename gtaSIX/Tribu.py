from agent import Agent
from random import *
from bibAll import *
from Humain import *

id=0
class Tribu:
    def __init__(self,Humain):
        global id
        self.level = 0
        self.humains=[Humain]
        self.x = Humain.x
        self.y = Humain.y
        id+=1
        self.humanID=Humain.ID
        self.ID=id

    def absorbe(self,Tribu):
        for h in Tribu.humains:
            self.humains.append(h)
            h.tribu=self

    def passage3(self):
        self.level=3

    def step(self):
        self.humanID=self.humains[0].ID

        match self.level:
            case 0:
                self.x = self.humains[0].x
                self.y = self.humains[0].y
                if len(self.humains)>1:
                    self.level=1
            case 1:
                self.x = self.humains[0].x
                self.y = self.humains[0].y
                if len(self.humains)>3:
                    self.level=2
            case 2:
                self.x = self.humains[0].x
                self.y = self.humains[0].y
            



    