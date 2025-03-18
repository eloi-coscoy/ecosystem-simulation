import sys
import datetime
from random import *
import math
import time
from meteo import Meteo

class Forest:
    def __init__(self,w,dx=50,dy=50):
        self.w=w
        self.dx = dx
        self.dy = dy
        self.pSpawn = 0.0001
        self.pFire = 0.0001
        self.grass = 0
        self.healthyTree = 1
        self.burningTree = 2
        self.burntTree = 3
        self.propagate = 0.8
        
        self.forest = [[0 for _ in range(self.dy)] for _ in range(self.dx)]
        self.forestDir = [[(int)(random()*4) for _ in range(self.dy)] for _ in range(self.dx)]

        
        self.densite = 0.8
        
        # Peupler la forêt
        for x in range(self.dx):
            for y in range(self.dy):
                if self.densite >= random():
                    self.forest[x][y] = self.healthyTree
        
        # Liste des cases à shuffle
        self.listeCase = [[0, 0] for _ in range(self.dx * self.dy)]
        z = 0
        for x in range(self.dx):
            for y in range(self.dy):
                self.listeCase[z][0] = x
                self.listeCase[z][1] = y
                z += 1

    def step(self):
        match self.w.meteo.state:
            case 0: #Soleil
                self.pFire = (100-self.w.meteo.hum)/100000 + self.w.meteo.temp/100000
                self.pSpawn = self.w.meteo.hum/100000 + self.w.meteo.temp/100000
            case 1: #Pluie 
                self.pFire = 0
                self.pSpawn = self.w.meteo.hum/50000 + self.w.meteo.temp/100000
                self.propagate = 0.4
            case 2: #Neige
                self.pFire = (100-self.w.meteo.hum)/100000 + self.w.meteo.temp/100000
                self.pSpawn = 0
                self.propagate = 0.6
        
        for i in range(len(self.listeCase)):
            self.Lindex = int(random() * len(self.listeCase))
            self.temp = self.listeCase[self.Lindex]
            self.listeCase[self.Lindex] = self.listeCase[i]
            self.listeCase[i] = self.temp
        
        # Mise à jour de l'automate
        for j in range(len(self.listeCase)):
            x = self.listeCase[j][0]
            y = self.listeCase[j][1]
            if self.forest[x][y] == 0:
                if random()<=self.pSpawn:
                    self.forest[x][y]=1
                else:
                    self.forest[x][y] = 0

            elif self.forest[x][y] == 2:
                self.forest[x][y] = 10
        
            elif self.forest[x][y] == 3:
                self.forest[x][y] = 0

            
            elif self.forest[x][y] > 3:
                self.forest[x][y]-=1
        
            elif (self.forest[x][y] == 1 and
                    ((((x-1) > 0 and self.forest[(x-1)][y] == 2) or
                    ((x+1) < self.dx and self.forest[(x+1)][y] == 2) or
                    ((y-1) > 0 and self.forest[x][(y-1)] == 2) or
                    ((y+1) < self.dy and self.forest[x][(y+1)] == 2)) and
                    random() <= self.propagate)
                    or random()<=self.pFire):
                self.forest[x][y] = 2
        

            

        
