import sys
import datetime
from random import *
import math
import time
from world import *

import pygame
from pygame.locals import *

density = 0.6
pSpawn = 0.01
pFire = 0.01

grass = 0
healthyTree = 1
burningTree = 2
burntTree = 3

nombreDePasMaximum = 1000
current = 0

for x in range(0,worldWidth-1):
    for y in range(0,worldHeight-1):
        if (density >= random()):
            world[x][y] = 1 #arbre normal 


#Itérations du monde 

newworld = world

while (current != nombreDePasMaximum):
    print(world)
    end = True
    tree_count = 0
    #Création du "prochain" modèle du monde
    for i in range(0,worldWidth-1):
        for j in range(0,worldHeight-1):
            newworld[x][y] = world[x][y]

            if (world[x][y] == 1):
                tree_count = tree_count+1
            
            #Il y a une chance que les arbres aparaissent
            if (world[x][y] == 0):

                if (random() < pSpawn):
                    newworld[x][y] = healthyTree
                else:
                    newworld[x][y] = grass

            #Si un arbre brûle, il ne brûle plus à la prochaine it
            elif (world[x][y] == burningTree):
                newworld[x][y] = burntTree
            #Si un arbre est brûlé, il devient de l'herbe à la prochaine it
            elif (world[x][y] == burntTree):
                newworld[x][y] = grass

            #Algorithme de propagation du feu 
            elif (world[x][y] == 1 and
                world[x-1][y] == 2 or
                world[x+1][y] == 2 or
                world[x][y-1] == 2 or
                world[x][y+1] == 2):
                newworld[x][y] = 2
            
            end = end and newworld[x][y] == world[x][y]
            
    for i in range(0,worldWidth-1):
        for j in range(0,worldHeight-1):
            world[x][y] = newworld[x][y]
    
    current = current + 1
                    

    
