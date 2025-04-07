
import sys
import datetime
from random import *
import math
import time

terrainFactor=[0,0.02,0.01,0.05,0.02,-1,0.01,0.02,-1]#Grass,Rock,Sand, le plus petit, le moins de changement
neighboorFactor=[0,0.4,0.1,0.01,0.4,4,0.1,0.4,4]#le plus grand, le plus influent

class Meteo :
    def __init__(self,world):
        # 0:soleil ; 1:pluie ; 2:neige
        self.state = 0
        self.world = world 

        self.meteoMap=[x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.tempMap=[x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.humMap=[x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.temp = 0
        self.hum = 0
        self.saison = 0 #0 été, 1 automne, 2 hiver, 3 printemps

        self.set_new_weather_condition(0)
        self.coordinates = [(i, j) for i in range(self.world.dx) for j in range(self.world.dy)]


    def step(self,tick):

        shuffle(self.coordinates)
        self.set_new_weather_condition(tick)


        for x,y in self.coordinates:
                if self.state==2 and self.tempMap[x][y]<0 and random()>=0.9:
                    self.world.terrain.snowMap[x][y]=1
                if self.world.terrain.snowMap[x][y]==1 and self.tempMap[x][y]>0  and random()>=0.5:
                    self.world.terrain.snowMap[x][y]=0
                #temp part
                if self.world.forest.forest[x][y]==2:
                    self.tempMap[x][y]=300
                else :
                    self.tempMap[x][y]=self.temp-self.world.terrain.heightMap[x][y]
                    heatNeigh=[]
                    if x > 0:
                        heatNeigh.append(self.tempMap[x-1][y])  # Haut
                    if x < self.world.dx - 1:
                        heatNeigh.append(self.tempMap[x+1][y])  # Bas
                    if y > 0:
                        heatNeigh.append(self.tempMap[x][y-1])  # Gauche
                    if y <self.world.dy - 1:
                        heatNeigh.append(self.tempMap[x][y+1])  # Droite
                    average_neighbor_temp = sum(heatNeigh) / len(heatNeigh)
                    self.tempMap[x][y] = (self.tempMap[x][y]*0.5 + average_neighbor_temp) / 1.5
                

                #humidity part
                terrainType=terrainFactor[self.world.terrain.terrainMap[x][y]]
                if terrainType==-1:
                    self.humMap[x][y]=100
                    continue
                if self.world.forest.forest[x][y]==1:
                    terrainType/=100
                if self.world.forest.forest[x][y]==2:
                    self.humMap[x][y]=2
                    continue
                terrainType*=0.5
                self.humMap[x][y]=(terrainType*self.hum+self.humMap[x][y])/(1+terrainType)

                neighbors = []
                total_weight = 0

                neighboorfactomult=1
                if x > 0:
                    neighbors.append((self.humMap[x-1][y], neighboorFactor[self.world.terrain.terrainMap[x-1][y]]*neighboorfactomult))  # Haut
                if x < self.world.dx - 1:
                    neighbors.append((self.humMap[x+1][y], neighboorFactor[self.world.terrain.terrainMap[x+1][y]]*neighboorfactomult))  # Bas
                if y > 0:
                    neighbors.append((self.humMap[x][y-1], neighboorFactor[self.world.terrain.terrainMap[x][y-1]]*neighboorfactomult))  # Gauche
                if y <self.world.dy - 1:
                    neighbors.append((self.humMap[x][y+1], neighboorFactor[self.world.terrain.terrainMap[x][y+1]]*neighboorfactomult))  # Droite

                if neighbors:
                    weighted_humidity_sum = sum(humidity * weight for humidity, weight in neighbors)
                    total_weight = sum(weight for _, weight in neighbors)
                    average_neighbor_humidity = weighted_humidity_sum / total_weight
                    self.humMap[x][y] = (self.humMap[x][y] + average_neighbor_humidity) / 2


    def set_new_weather_condition(self,tick):
        self.state=2
        self.hum= randint(0,50)
        self.temp= self.fonction_temp(tick)+self.fonction_alteration_saison(tick)


    #simulation rechauffement climatique
    def fonction_temp(self,tick):
        mult=60
        if tick <= 3000/mult:
            return 20+tick/200*mult
        elif tick <=4000/mult:
            return 35 + (tick-3000/mult)/50*mult
        elif tick <=7000/mult :
            return 55 - (tick-4000/mult)/100*mult
        else :
            return 25
        
    def fonction_alteration_saison(self, tick):
        print(tick)
        if tick % 100 == 0:
            print(self.saison)
            self.saison = (self.saison + 1) % 4
            print(self.saison)


        match self.saison:
            case 0:
                return 10 - 10 * (tick % 100) / 100
            case 1:
                return -5 + 15 * (tick % 100) / 100
            case 2:
                return -15 + 10 * (tick % 100) / 100
            case 3:
                return 0 - 15 * (tick % 100) / 100
            



    
        