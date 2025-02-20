import sys
import datetime
from random import *
import math
import time

import pygame
from pygame.locals import *  

class Forest:
    def __init__(self,dx=50,dy=50):
        self.dx = dx
        self.dy = dy
        self.pSpawn = 0.01
        self.pFire = 0.01
        self.grass = 0
        self.healthyTree = 1
        self.burningTree = 2
        self.burntTree = 3
        
        self.forest = [[0 for _ in range(self.dy)] for _ in range(self.dx)]
        
        self.delai = 500
        
        self.nombreDePasMaximum = 10000
        self.it = 0
        
        self.densite = 0.6
        
        # Peupler la forêt
        for x in range(self.dx-1):
            for y in range(self.dy-1):
                if self.densite >= random():
                    self.forest[x][y] = self.healthyTree

        self.forest[self.dx//2][self.dy//2] = self.burningTree
        
        # Liste des cases à shuffle
        self.listeCase = [[0, 0] for _ in range(self.dx * self.dy)]
        z = 0
        for x in range(self.dx-1):
            for y in range(self.dy-1):
                self.listeCase[z][0] = x
                self.listeCase[z][1] = y
                z += 1

    def step(self):
        while self.it != self.nombreDePasMaximum:
            # 1a - Affiche de l'état courant dans la fenêtre graphique (toutes les cellules)
            # Affiche le nouveau monde
            
            # Shuffle
            for i in range(len(self.listeCase)-1):
                self.Lindex = int(random() * len(self.listeCase))
                self.temp = self.listeCase[self.Lindex]
                self.listeCase[self.Lindex] = self.listeCase[i]
                self.listeCase[i] = self.temp
            
            # Mise à jour de l'automate
            for j in range(len(self.listeCase)-1):
                x = self.listeCase[j][0]
                y = self.listeCase[j][1]
                if self.forest[x][y] == 0:
                    self.forest[x][y] = 0

                elif self.forest[x][y] == 2:
                    self.forest[x][y] = 3
            
                elif self.forest[x][y] == 3:
                    self.forest[x][y] = 0
            
                elif (self.forest[x][y] == 1 and
                      ((x-1) > 0 and self.forest[(x-1)][y] == 2) or
                      ((x+1) < self.dx and self.forest[(x+1)][y] == 2) or
                      ((y-1) > 0 and self.forest[x][(y-1)] == 2) or
                      ((y+1) < self.dy and self.forest[x][(y+1)] == 2)):
                    self.forest[x][y] = 2
            
            self.it += 1
