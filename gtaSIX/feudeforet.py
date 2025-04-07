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
        self.fruit = [[0 for _ in range(self.dy)] for _ in range(self.dx)]


        
        self.densite = 0.6
        
        
        # Liste des cases à shuffle
        self.listeCase = [[0, 0] for _ in range(self.dx * self.dy)]
        z = 0
        for x in range(self.dx):
            for y in range(self.dy):
                self.listeCase[z][0] = x
                self.listeCase[z][1] = y
                z += 1

    def step(self):
        # Calculate probabilities based on weather state
        if self.w.meteo.state == 0:  # Soleil
            self.pFire = (100 - self.w.meteo.hum) / 100000 + self.w.meteo.temp / 100000
            self.pSpawn = self.w.meteo.hum / 100000 + self.w.meteo.temp / 100000
            self.propagate = 0
        elif self.w.meteo.state == 1:  # Pluie
            self.pFire = 0
            self.pSpawn = self.w.meteo.hum / 50000 + self.w.meteo.temp / 100000
            self.propagate = 0.4
        elif self.w.meteo.state == 2:  # Neige
            self.pFire = (100 - self.w.meteo.hum) / 100000 + self.w.meteo.temp / 100000
            self.pSpawn = 0
            self.propagate = 0.6

        # Shuffle the listeCase
        for i in range(len(self.listeCase) - 1, 0, -1):
            j = int(random() * (i + 1))
            self.listeCase[i], self.listeCase[j] = self.listeCase[j], self.listeCase[i]

        # Update the automaton
        for j in range(len(self.listeCase)//2):
            x = self.listeCase[j][0]
            y = self.listeCase[j][1]
            if self.forest[x][y] == 1 and random() < 0.1:
                self.fruit[x][y] = min(self.fruit[x][y] + 1, 5)

            if self.forest[x][y] == 0:
                if (self.w.terrain.terrainMap[x][y] not in [5, 8, 2, 6, 3] and
                    self.w.terrain.objectMap[x][y] == 0 and
                    self.w.agentMap[x][y] == 0 and
                    any(self.forest[nx][ny] == 1 for nx, ny in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)] if 0 <= nx < self.dx and 0 <= ny < self.dy)):
                    self.forest[x][y] = 1 if random() <= self.pSpawn*10 else 0
                if random() <= self.pSpawn :
                    self.forest[x][y]=1

            

            elif self.forest[x][y] == 2:
                self.fruit[x][y] = 0
                self.forest[x][y] = 10

            elif self.forest[x][y] == 3:
                self.forest[x][y] = 0

            elif self.forest[x][y] > 3:
                self.forest[x][y] -= 1

            elif self.forest[x][y] == 1:
                if (any(self.forest[nx][ny] == 2 for nx, ny in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)] if 0 <= nx < self.dx and 0 <= ny < self.dy) and
                    random() <= self.propagate) or random() <= self.pFire:
                    self.forest[x][y] = 2
        

            

        
