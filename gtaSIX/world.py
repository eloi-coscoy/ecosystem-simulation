
import sys
import datetime
from random import *
import math
import time

from feudeforet import Forest
from meteo import*

#Dimensions du monde

worldWidth = 100
worldHeight = 100
altMax = 100

class World:
    def __init__(self,dx,dy):
        self.dx=dx
        self.dy=dy
        self.heightMap = [x[:] for x in [[0] * dx] * dy]
        self.terrainMap = [x[:] for x in [[0] * dx] * dy]
        self.agentMap = [x[:] for x in [[0] * dx] * dy]
        self.agentDirMap=[x[:] for x in [[0] * dx] * dy]
        self.agentList=[]
        self.preyList=[]
        self.predatorList=[]
        self.forest: Forest=Forest(self,dx,dy)
        self.meteo = Meteo(self)

    def addPrey(self,prey):
        self.preyList.append(prey)
        self.agentList.append(prey)

    def addPredator(self,predator):
        self.predatorList.append(predator)
        self.agentList.append(predator)

    def step(self, it):
        self.agentDirMap=[x[:] for x in [[0] * self.dx] * self.dy]
        for agent in self.agentList:
            agent.step()
        if random()>0.9:
            self.forest.step()
        self.meteo.step()
    