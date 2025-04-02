
import sys
import datetime
from random import *
import math
import time

from bibAll import *
from feudeforet import Forest
from meteo import*
from Terrain import *

#Dimensions du monde

worldWidth = 100
worldHeight = 100
altMax = 100

class World:
    def __init__(self,dx,dy,seed1,nbBiome=4,tailleMin=10):
        seed(seed1)
        self.dx=dx
        self.dy=dy
        self.agentMap = [x[:] for x in [[0] * dx] * dy]
        self.agentDirMap=[x[:] for x in [[0] * dx] * dy]
        self.agentList=[]
        self.preyList=[]
        self.predatorList=[]
        self.humanList=[]
        self.forest: Forest=Forest(self,dx,dy)
        self.terrain=Terrain(self,nbBiome,tailleMin)
        self.meteo = Meteo(self)
        

    def addPrey(self,prey):
        self.preyList.append(prey)
        self.agentList.append(prey)

    def addPredator(self,predator):
        self.predatorList.append(predator)
        self.agentList.append(predator)

    def addHuman(self,human):
        self.humanList.append(human)
        self.agentList.append(human)

    def step(self, it):
        self.agentDirMap=[x[:] for x in [[0] * self.dx] * self.dy]
        for agent in self.agentList:
            agent.step()
        if random()>0.9:
            self.forest.step()
        self.meteo.step()

        #clear the dead
        self.agentList=[agent for agent in self.agentList if agent.alive]
        self.predatorList=[agent for agent in self.predatorList if agent.alive]
        self.preyList=[agent for agent in self.preyList if agent.alive]
        self.humanList=[agent for agent in self.humanList if agent.alive]


                

    