
import sys
import datetime
from random import *
import math
import time
from scipy.ndimage import gaussian_filter

from bibAll import *


#BIOME :
#1 : plaine
#2 : forêt
#3 : colline
#4 : désert
#5 : plage
#6 : mer
#7 : montagne
#8 : marécage


class Terrain:
    def __init__(self,w,nbBiome,tailleMin):
        self.world=w
        self.heightMap = generate_perlin_noise_2d((self.world.dx,self.world.dy),10,5,15)
        self.peakMap = generate_perlin_noise_2d((self.world.dx,self.world.dy),100,0,60,pers=0.9,oct=6,lac=4.)
        self.peakMapD = generate_perlin_noise_2d((self.world.dx,self.world.dy),10,1,11)
        self.lakeMap =[x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.swampMap = [x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.snowMap = [x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.objectMap = [x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.objectMapDir = [x[:] for x in [[0] * self.world.dx] * self.world.dy]

        self.coordinates = [(i, j) for i in range(self.world.dx) for j in range(self.world.dy)]

        self.terrainMap = [x[:] for x in [[0] * self.world.dx] * self.world.dy]
        self.init(nbBiome,tailleMin)
    
    def init(self,nbBiome,tailleMin):
        swampnoise = generate_perlin_noise_2d((self.world.dx,self.world.dy),4,0,1,lac=1,pers=0.9)
        for y in range(self.world.dy):
            for x in range(self.world.dx):
                if swampnoise[y][x]>=0.6:
                    self.swampMap[y][x]=1
        self.generate_biome(nbBiome,tailleMin)
        self.generate_map()

    def generate_point_biome(self,numberBiome, minimal_size):
        biome_map = [[0] * self.world.dx for _ in range(self.world.dy)]
        placed_biomes = []
        max_try = self.world.dx*self.world.dy

        center_x = self.world.dx // 2
        center_y = self.world.dy // 2
        radius = min(center_x, center_y)

        # Faire le cercle d'eau autour de l'ile
        for y in range(self.world.dy):
            for x in range(self.world.dx):
                if x==0 or x==self.world.dx-1 or y==0 or  y==self.world.dy-1:
                    biome_map[y][x] = 6
                distance = np.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)
                if abs(distance - radius) < 0.5:
                    biome_map[y][x] = 6

        radius-=4
        # Faire le cercle de plage autour de l'ile
        for y in range(self.world.dy):
            for x in range(self.world.dx):
                distance = np.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)
                if abs(distance - radius) < 0.5:
                    biome_map[y][x] = 5
        radius-=2#c'est celui la qui vas definir la limite des point de spawn

        biomeList=[1,2,3,4,7,8]
        for h in range(1, numberBiome + 1):
            placed = False
            for s in range(max_try):
                x = randint(0, self.world.dx - 1)
                y = randint(0, self.world.dy - 1)
                good_place = True

                # Vérifie si l'emplacement est valide par rapport aux bord
                distance = np.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)
                if  distance >= radius or  x==0 or x==self.world.dx-1 or y==0 or  y==self.world.dy-1:
                    good_place = False
                    continue
                # Vérifie si l'emplacement est valide par rapport aux biomes déjà placés
                for (bx, by) in placed_biomes:

                    if abs(x - bx) < minimal_size and abs(y - by) < minimal_size:
                        good_place = False
                        break

                if good_place:
                    biome_map[y][x] = biomeList[(h-1)%6]
                    placed_biomes.append((x, y))
                    placed = True
                    break

            if not placed:
                break
        return biome_map

    def generate_biome(self, nbbiome, taillemin):
        chancebiome=[1,1,1,1,1,0.2,0.1,1,1]
        biome_map=self.generate_point_biome(nbbiome,taillemin)
        listeCase = [[0, 0] for _ in range(self.world.dx * self.world.dy)]
        order=[0,1,2,3]
        z = 0
        for x in range(self.world.dx):
            for y in range(self.world.dy):
                listeCase[z][0] = x
                listeCase[z][1] = y
                z += 1
        complete =False
        while not complete: #Continue while there is a 0
            shuffle(listeCase)
            complete=True
            for x,y in listeCase: 
                if biome_map[x][y]!=0:
                    continue
                shuffle(order)
                for i in order:
                    match i :
                        case 0:
                            if (x-1) > 0 and biome_map[(x-1)][y] != 0 and chancebiome[biome_map[(x-1)][y]] >= random():
                                biome_map[x][y]=biome_map[(x-1)][y]
                                break
                        case 1:
                            if (x+1) < self.world.dx and biome_map[(x+1)][y] != 0 and chancebiome[biome_map[(x+1)][y]] >= random():
                                biome_map[x][y]= biome_map[(x+1)][y]
                                break
                        case 2:
                            if (y-1) > 0 and biome_map[x][(y-1)] != 0 and chancebiome[biome_map[x][(y-1)]] >= random():
                                biome_map[x][y]=biome_map[x][(y-1)]
                                break
                        case 3: 
                            if (y+1) < self.world.dy and biome_map[x][(y+1)] != 0 and chancebiome[biome_map[x][(y+1)]] >= random():
                                biome_map[x][y]= biome_map[x][(y+1)]
                                break
                if biome_map[x][y]==0:
                    complete=False
            
        self.biome_map= biome_map

    def generate_map(self):
        for x in range(self.world.dx):
            for y in range(self.world.dy):
                match self.biome_map[x][y]:
                    case 1:
                        self.spawn_plaine(x,y)
                    case 2:
                        self.spawn_foret(x,y)
                    case 3:
                        self.spawn_colline(x,y)
                    case 4:
                        self.spawn_desert(x,y)
                    case 5: 
                        self.spawn_beach(x,y)
                    case 6: 
                        self.spawn_sea(x,y)
                    case 7: 
                        self.spawn_mountain(x,y)
                    case 8: 
                        self.spawn_swamp(x,y)
        self.heightMap=gaussian_filter(self.heightMap, sigma=1)
        for x in range(self.world.dx):
            for y in range(self.world.dy):
                if self.biome_map[x][y]==6:
                    self.heightMap[x][y]=0
                if self.terrainMap[x][y]==8:
                    self.heightMap[x][y]=4


    def spawn_plaine(self,x,y):
        self.world.meteo.humMap[x][y]=10
        self.terrainMap[x][y]=1 #grass
        if random() <= 0.1:
            self.world.forest.forest[x][y]=1
        self.heightMap[x][y]*=0.7
        #if random() <= 0.5 and self.world.forest.forest[x][y] == 0:
            #self.objectMap[x][y] = 6

    def spawn_foret(self,x,y):
        self.world.meteo.humMap[x][y]=40

        self.terrainMap[x][y]=4 #dark grass
        if random() <= 0.7:
            self.world.forest.forest[x][y]=1

    def spawn_colline(self,x,y):
        self.world.meteo.humMap[x][y]=10

        self.terrainMap[x][y]=1 #grass
        if random() <= 0.1:
            self.world.forest.forest[x][y]=1
        self.heightMap[x][y]*=1.5

    def spawn_desert(self,x,y):
        self.world.meteo.humMap[x][y]=5

        self.terrainMap[x][y]=2 #red rock
        self.heightMap[x][y]*=0.5
        if random() >= 0.99:
            self.objectMap[x][y]=5
            self.objectMapDir[x][y]=randint(0,3)

    def spawn_beach(self,x,y):
        self.world.meteo.humMap[x][y]=50

        self.terrainMap[x][y]=3 #sand
        self.heightMap[x][y]*=0.1
        if random() >= 0.97:
            self.objectMap[x][y]=7
            self.objectMapDir[x][y]=randint(0,3)

    def spawn_mountain(self,x,y):

        if self.peakMapD[x][y]/10>0.55:
            self.world.meteo.humMap[x][y]=40
            self.terrainMap[x][y]=4  
            if random() <= 0.4:
                self.world.forest.forest[x][y]=1  
        else:        
            self.terrainMap[x][y]=6 #rock
            self.world.meteo.humMap[x][y]=5

        self.heightMap[x][y]=self.peakMap[x][y]/(0.15*self.peakMapD[x][y])

    def spawn_swamp(self,x,y):

        if self.swampMap[x][y]==1:
            self.world.meteo.humMap[x][y]=100

            self.heightMap[x][y]=4
            self.terrainMap[x][y]=8 #swamp water
        else:
            self.terrainMap[x][y]=7 #dark swamp grass
            self.world.meteo.humMap[x][y]=80

            if random() <= 0.1:
                self.world.forest.forest[x][y]=1
        self.heightMap[x][y]*=0.5

    def spawn_sea(self,x,y):
        self.world.meteo.humMap[x][y]=100

        self.terrainMap[x][y]=5 #water
        self.heightMap[x][y]=0

    def step(self):
        shuffle(self.coordinates)
        for x,y in self.coordinates:
            if self.terrainMap[x][y] in [1,4,7] and random()>=0.9 :
                if self.world.meteo.humMap[x][y]>=60:
                    self.terrainMap[x][y]=7
                elif self.world.meteo.humMap[x][y]>=35:
                    self.terrainMap[x][y]=4
                else :
                    self.terrainMap[x][y]=1

