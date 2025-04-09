
import sys
import datetime
from random import *
import math
import time

terrainFactor=[0,0.01,0.005,0.05,0.01,-1,0.005,0.01,-1]#Grass,Rock,Sand, le plus petit, le moins de changement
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
                neighboorfactomult=0.1

                if self.state==2 and self.tempMap[x][y]<0 and random()>=0.9 and self.world.terrain.terrainMap[x][y] not in [5,8]:
                    self.world.terrain.snowMap[x][y]=1
                if self.world.terrain.snowMap[x][y]==1 and self.tempMap[x][y]>0  and random()>=0.5:
                    self.world.terrain.snowMap[x][y]=0
                #temp part
                if self.world.forest.forest[x][y]==2:
                    self.tempMap[x][y]=300
                else :
                    self.tempMap[x][y]=self.temp-self.world.terrain.heightMap[x][y]/1.5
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
                

                #humidity parts
                terrainType=terrainFactor[self.world.terrain.terrainMap[x][y]]
                if terrainType==-1:
                    self.humMap[x][y]=100
                    continue
                if self.world.forest.forest[x][y]==1:
                    terrainType/=2
                    neighboorfactomult=0.5

                if self.world.forest.forest[x][y]==2:
                    self.humMap[x][y]=2
                    continue
                terrainType*=0.5
                self.humMap[x][y]=(terrainType*self.hum+self.humMap[x][y])/(1+terrainType)

                neighbors = []
                total_weight = 0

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
        Meteotick=tick*10
        if self.state in [1,2]:
            self.hum=95
            if self.state ==1 and self.temp<=5 and random()<=0.75:
                self.state=2
        else:
            self.hum=  self.fonction_hum(Meteotick)+self.fonction_alteration_saison_hum(Meteotick)+ random()*10-5

        self.temp= self.fonction_temp(Meteotick)+ random()*4-2+ self.fonction_alteration_saison_temp(Meteotick)
        if random()>=0.8:
            if random()<= self.fonction_state(Meteotick)* self.fonction_alteration_saison_state(Meteotick):
                if self.temp <=5 and random()<=0.75:
                    self.state = 2
                else :
                    self.state=1
            else :
                self.state=0

                


    #simulation rechauffement climatique
    def fonction_temp(self, tick):
        if tick <= 3000 :
            return 10 + tick /150 
        elif tick <= 4000 :
            return 30 + (tick - 3000) / 100
        elif tick <= 7000 :
            return 40 - (tick - 4000) / 75
        else:
            return 10
    
    def fonction_hum(self,tick):
        if tick <= 3000:
            return 30-tick/300
        elif tick <=4000:
            return 20 - (tick-3000)/100
        elif tick <=7000 :
            return 5 + (tick-4000)/150
        else :
            return 25
        
    def fonction_state(self, tick):
        if tick <= 3000 :
            return 0.2 - tick / 300 
        elif tick <= 4000 :
            return 0.1 - (tick - 3000 ) / 100  
        elif tick <= 7000 :
            return 0.05 + (tick - 4000 ) / 150 
        else:
            return 0.2
        
    def fonction_alteration_saison_temp(self, tick):
        if tick % 400 <= 100:
            self.saison = 0
        elif tick % 400 <= 200:
            self.saison = 1
        elif tick % 400 <= 300:
            self.saison = 2
        else :
            self.saison = 3

        match self.saison:
            case 0:
                return 20 - 15 * (tick % 100) / 100
            case 1:
                return 5 - 20 * (tick % 100) / 100
            case 2:
                return -15 + 15 * (tick % 100) / 100
            case 3:
                return 0 + 20 * (tick % 100) / 100          
            

    def fonction_alteration_saison_hum(self, tick):
        match self.saison:
            case 0:
                return 1 +1 * (tick % 100) / 100
            case 1:
                return 2 
            case 2:
                return 2 - 0.5 * (tick % 100) / 100
            case 3:
                return 1.5 - 0.5 * (tick % 100) / 100
            

    def fonction_alteration_saison_state(self, tick):
        match self.saison:
            case 0:
                return 1
            case 1:
                return 2
            case 2:
                return 1.5
            case 3:
                return 1.3

