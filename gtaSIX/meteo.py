
import sys
import datetime
from random import *
import math
import time


class Meteo :
    def __init__(self,world):
        # 0:soleil ; 1:pluie ; 2:neige


        self.state = 0
        self.world = world 

        self.meteoMap=[x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.tempMap=[x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.humMap=[x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.targetTemp = 10
        self.targetHum = 0
        self.dureeState = 0
        self.statePower = 0

        self.temp = 15
        self.hum = 0
        self.newState()

    def step(self):

        if self.dureeState == 0 :
            self.newState()

        match self.state :
            case 0 :
                self.soleil()
            case 1 :
                self.pluie()
            case 2 :
                self.neige()
        self.dureeState -= 1

    def soleil(self):
        self.hum = (self.hum + 2*self.targetHum)/3
        self.temp = (self.temp + self.targetTemp)/2

    def pluie(self):
        self.hum = self.targetHum
        self.temp = (self.temp + self.targetTemp)/2

    def neige(self):
        self.hum = self.targetHum
        self.temp = (self.temp + 2*self.targetTemp)/3

    def spawnPluie(self):
        self.state = 1
        self.targetHum = 90 + (int)(random()*10)
        self.targetTemp = self.temp + (int)(random()*6)-4
        self.dureeState = 180
    
    def spawnSoleil(self):
        self.state = 0
        self.targetHum = 30 + (int)(random()*10)
        self.targetTemp = self.temp + (int)(random()*6)
        self.dureeState = 180
    
    def spawnNeige(self):
        self.state = 2
        self.targetHum = 80 + (int)(random()*10)
        self.targetTemp = 0 + (int)(random()*6)-4
        self.dureeState = 180
        

    def newState(self):
        etat = (int)(random()*3)
        match etat:
            case 0:
                self.spawnSoleil()
            case 1:
                self.spawnPluie()
            case 2:
                self.spawnNeige()

        
        
        



    
        