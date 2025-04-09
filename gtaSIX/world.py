
import sys
import datetime
from random import *
import math
import time
from abc import ABC,abstractmethod

from bibAll import *
from feudeforet import Forest
from meteo import*
from Terrain import *

#Dimensions du monde


class World:
    def __init__(self,dx,dy,seed1,nbBiome=4,tailleMin=10,nombreSpawn=15):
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
        self.meteo = Meteo(self)
        self.terrain=Terrain(self,nbBiome,tailleMin)

        self.nombreSpawn=nombreSpawn
        self.spawn()
        

    def spawn(self):
        i=0
        while(i<self.nombreSpawn):
            catch=True
            while catch:
                x=randint(0,self.dx-1)
                y=randint(0,self.dy-1)
                if self.spawnable(x,y):
                    self.addPredator(PredatorAgent(x,y,self))
                    catch=False
            i+=1
        i=0
        while(i<self.nombreSpawn):
            catch=True
            while catch:
                x=randint(0,self.dx-1)
                y=randint(0,self.dy-1)
                if self.spawnable(x,y):
                    self.addPrey(PreyAgent(x,y,self))
                    catch=False
            i+=1
        i=0
        while(i<self.nombreSpawn-5):
            catch=True
            while catch:
                x=randint(0,self.dx-1)
                y=randint(0,self.dy-1)
                if self.spawnable(x,y):
                    self.addHuman(Humain(x,y,self))
                    catch=False
            i+=1
        

    def spawnable(self,x,y):
        return self.agentMap[x][y]==0 and self.terrain.objectMap[x][y]==0 and self.forest.forest[x][y]==0 and not self.terrain.terrainMap[x][y] in [5,8,3]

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
        if random()>0.5:
            self.forest.step()
        self.meteo.step(it)
        self.terrain.step()
        #clear the dead
        self.agentList=[agent for agent in self.agentList if agent.alive]
        self.predatorList=[agent for agent in self.predatorList if agent.alive]
        self.preyList=[agent for agent in self.preyList if agent.alive]
        self.humanList=[agent for agent in self.humanList if agent.alive]


class Agent(ABC): #Basic Agent Class
    def __init__(self, x, y, w, type, strength=60, swiftness=60, hotres=60, coldres=60, hungres=60, parent=None):
        self.x = x
        self.y = y
        self.alive = True
        self.w : World= w  # Assuming World is defined elsewhere
        self.type = type

        if parent:
            # Initialize based on parent attributes
            self.strength = max(0, min(parent.strength + randint(-5, 5), 100))
            self.swiftness = max(0, min(parent.swiftness + randint(-5, 5), 100))
            self.hotres = max(0, min(parent.hotres + randint(-5, 5), 100))
            self.coldres = max(0, min(parent.coldres + randint(-5, 5), 100))
            self.hungres = max(0, min(parent.hungres + randint(-5, 5), 100))
        else:
            # Initialize with provided or default values
            self.strength = strength
            self.swiftness = swiftness
            self.hotres = hotres
            self.coldres = coldres
            self.hungres = hungres

    @abstractmethod
    def step(self):
        pass

    
visionHum= [[(0,-1),(0,-2),(1,-1),(1,-2),(-1,-1),(-1,-2),(-1,1),(-1,0),(1,0),(1,1)],[(2, 1), (2, 0), (2, -1), (1, 1), (1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, -1)]
]
dirChanger=1

id=0
class Humain(Agent): #AgentID = 3
    
    def __init__(self,x,y,w,par=None):
        
        global id
        super().__init__(x,y,w,3,parent=par)
        
        self.pertePassif=(100-self.hungres)//10
        self.perteActive=(110-self.strength)//10
        self.p_dep=self.swiftness/100
        self.p_repr=0.003
        self.dir=0
        self.maxEnergie =1000
        self.energie = self.maxEnergie
        self.w.agentMap[x][y]=3
        id+=1
        self.ID=id
        self.foodStock=0
        self.woodStock=0
        self.mission=None
        self.chemDir=None
        self.follchemDir=False
        

        self.init(par)

    def init(self,par):
        if par :
            self.tribu=par.tribu
            self.tribu.humains.append(self)

        else:
            self.tribu = Tribu(self,self.w)

        
    def starve(self):
        if self.energie <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0
    
    def premove(self):
        global dirChanger
        newx,newy = self.x,self.y
        match self.dir:
            case 0:
                newy=max(self.y-1,0)
            case 1:
                newx=min(self.x+1,self.w.dx-1)
            case 2:
                newy=min(self.y+1,self.w.dy-1)
            case 3:
                newx=max(self.x-1,0)

        next = self.w.forest.forest[newx][newy]
        if next in [1,2,3] or self.w.terrain.objectMap[newx][newy] in [5,2,7,8] or self.w.terrain.terrainMap[newx][newy] in [5,8] or self.w.agentMap[newx][newy] not in [0,1,2] or self.w.meteo.tempMap[newx][newy]>=80:
            if self.follchemDir:
                self.follchemDir=False

            self.dir = (self.dir + dirChanger)%4
            if random() >= 0.75:
                dirChanger*=-1
                return False
            return self.premove()
        return True 
    
    def move(self):
        self.w.agentMap[self.x][self.y]=0
        match self.dir:
            case 0:
                self.y=max(self.y-1,0)
            case 1:
                self.x=min(self.x+1,self.w.dx-1)
            case 2:
                self.y=min(self.y+1,self.w.dy-1)
            case 3:
                self.x=max(self.x-1,0)
        if self.w.agentMap[self.x][self.y] == 1:
            self.chasser_prey()
        elif self.w.agentMap[self.x][self.y] == 2:
            self.chasser_pred()
        if not self.alive:
            return
        self.w.agentMap[self.x][self.y] = 3

    def repr(self):
        if random() < self.p_repr :
            dir=[
                (self.x, self.y - 1),  # Case au-dessus
                (self.x, self.y + 1),  # Case en dessous
                (self.x - 1, self.y),  # Case à gauches
                (self.x + 1, self.y)   # Case à droite
            ]
            shuffle(dir)
            found=False
            for x,y in dir:
                if not (self.w.forest.forest[x][y] in [1,2,3] or self.w.terrain.objectMap[x][y] in [5,2] or self.w.terrain.terrainMap[x][y] in [5,8] or self.w.agentMap[x][y]!=0):
                    found=True
                    break
            if found:
                self.w.addHuman(Humain(x,y,self.w,self))
                self.energie-=10


    def chasser_prey(self):
        for prey in self.w.preyList:
            if prey.x == self.x and prey.y == self.y:
                prey.alive = False
        if self.tribu.level>=3:
            self.foodStock+=max(500+self.energie-self.maxEnergie,0)
        self.energie = min(self.energie+500,self.maxEnergie)

    def poursuite(self):
        if self.dir>=2:
            mult=-1
        else:
            mult=1

        for (x,y) in visionHum[self.dir%2]:
            trueX,trueY=x*mult+self.x,y*mult+self.y

            if self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] in [1,2]:
                self.dir=chose_dir_follow((self.x,self.y),(trueX,trueY))
                return 

        comp=self.tribu.level
        if comp in [1,2] and self.tribu.humanID == self.ID:
            comp=0
        match comp:
            case 0:
                if random()>=0.5:
                    self.dir =  randint(0, 3)

            case 1,2:
                self.dir = chose_dir_follow((self.x,self.y),(self.tribu.x,self.tribu.y))
            case 3:
                self.dir=chose_dir_follow((self.x,self.y),(self.tribu.x,self.tribu.y))


    def chasser_pred(self):
        for pred in self.w.predatorList:
            if pred.alive and pred.x == self.x and pred.y == self.y:
                if self.strength >= pred.strength:
                    pred.alive = False
                    
                    if self.tribu.level>=3:
                        self.foodStock+=max(500+self.energie-self.maxEnergie,0)
                    self.energie = min(self.energie+500,self.maxEnergie)
                else:
                    self.alive = False
                    pred.energie = min(pred.energie+250,pred.maxEnergie)
                return


    def cueillir(self):
        directions = [
                (max(self.x-1, 0), self.y),    # Case à gauche
                (min(self.x+1, self.w.dx-1), self.y),  # Case à droite
                (self.x, max(self.y-1, 0)),    # Case en haut
                (self.x, min(self.y+1, self.w.dy-1))   # Case en bas
            ]
        if self.tribu.level >=3:
            for dx, dy in directions:
                if self.w.forest.fruit[dx][dy] > 0:
                    self.w.forest.fruit[dx][dy] -= 1
                    if self.energie >= self.maxEnergie:
                        self.foodStock+=100
                    else:
                        self.energie = min(self.energie + 100, self.maxEnergie)
                        
        else:
            if self.energie < self.maxEnergie:
                for _ in range(int((self.maxEnergie - self.energie) // 100)):
                    for dx, dy in directions:
                        if self.w.forest.fruit[dx][dy] > 0:
                            self.w.forest.fruit[dx][dy] -= 1
                            self.energie = min(self.energie + 100, self.maxEnergie)
                            if self.energie >= self.maxEnergie:
                                return

    def starve(self):
        if self.energie <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0
    
    def absorbHuman(self):
        directions = [
                (max(self.x-1, 0), self.y),    # Case à gauche
                (min(self.x+1, self.w.dx-1), self.y),  # Case à droite
                (self.x, max(self.y-1, 0)),    # Case en haut
                (self.x, min(self.y+1, self.w.dy-1)),   # Case en bas

                (max(self.x-1, 0), max(self.y-1, 0)),    # Case à gauche
                (min(self.x+1, self.w.dx-1), min(self.y+1, self.w.dy-1)),  # Case à droite
                (max(self.x-1, 0), max(self.y-1, 0)),    # Case en haut
                (min(self.x+1, self.w.dx-1), min(self.y+1, self.w.dy-1))   # Case en bas
            ]
        for x,y in directions:
            if self.w.agentMap[x][y]==3:
                for human in self.w.humanList:
                    if human.x==x and human.y==y and human.tribu.ID != self.tribu.ID:
                        if self.tribu.level < human.tribu.level:
                            human.tribu.absorbe(self.tribu)
                            return
                        self.tribu.absorbe(human.tribu)
                        return

    def good_place(self):
        placed=False
        x,y=self.x,self.y
        placed=True

        if placed:
            self.tribu.x=x
            self.tribu.y=y
            self.tribu.passage3()
        return
    
    def askMission(self):
        self.tribu.giveMission(self)
    
    def retributionMission(self):
        if self.mission != None:
            self.tribu.takeDuty(self.mission)
            match self.mission.type:
                case 0:
                    self.foodStock-=self.mission.objnow
                case 1:
                    self.woodStock-=self.mission.objnow
            self.mission=None
            
        self.chemDir=None
        self.follchemDir=False
        self.askMission()


    def chopWood(self,noWood=False):
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dx, dy in directions:
            nx, ny = self.x + dx, self.y + dy
            if self.w.forest.forest[nx][ny]==1:
                self.w.forest.forest[nx][ny]=0
                self.w.forest.fruit[nx][ny]=0
                if not noWood:
                    self.woodStock+=10
                return True
        return False
            


    def missionWoodDep(self):
        if self.dir>=2:
            mult=-1
        else:
            mult=1

        for (x,y) in visionHum[self.dir%2]:
            trueX,trueY=x*mult+self.x,y*mult+self.y

            if self.w.forest.forest[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] ==1:
                self.dir=chose_dir_follow((self.x,self.y),(trueX,trueY))

        if random()>=0.9:
            self.dir =  randint(0, 3)

    def missionFoodDep(self):
        if self.dir>=2:
            mult=-1
        else:
            mult=1

        for (x,y) in visionHum[self.dir%2]:
            trueX,trueY=x*mult+self.x,y*mult+self.y

            if self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] in [1,2] or self.w.forest.fruit[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)]>0:
                self.dir=chose_dir_follow((self.x,self.y),(trueX,trueY))

        if random()>=0.9:
            self.dir =  randint(0, 3)

    def checkTribu(self):
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dx, dy in directions:
            nx, ny = self.x + dx, self.y + dy
            if nx == self.tribu.x and ny == self.tribu.y:
                return True
        return False

    def go_back_home(self):
        if self.chemDir:
            self.dir = self.chemDir[0]
            self.chemDir= self.chemDir[1:]

    def addChemDir(self):
        obstacles=[x[:] for x in [[False] * self.w.dx] * self.w.dy]
        for x in range(self.w.dy):
            for y in range(self.w.dx):
                if self.w.forest.forest[x][y] in [2,3] or self.w.terrain.objectMap[x][y] in [5,2,7,8] or self.w.terrain.terrainMap[x][y] in [5,8] or self.w.agentMap[x][y] not in [0,1,2]:
                    obstacles[x][y]=True
        self.chemDir=traduce_to_dir(rrt((self.y,self.x),(self.tribu.y,self.tribu.x),(self.w.dx,self.w.dy),obstacles))
        if self.chemDir==None:
            self.follchemDir=False
        else :
            self.follchemDir=True


    def step(self):
        if(not self.alive):
           return
        self.tribu.step()
        perteTemp=0
        if self.w.meteo.tempMap[self.x][self.y]>=25:
            perteTemp=(self.w.meteo.tempMap[self.x][self.y]-25)//3*(self.hotres/100)
        elif self.w.meteo.tempMap[self.x][self.y]<=15:
            perteTemp=(self.w.meteo.tempMap[self.x][self.y]+15)//3*(self.coldres/100)

        self.energie-=self.pertePassif+perteTemp
        self.repr()
        match self.tribu.level:
            case 0:
                if(not self.alive):
                    return

                if self.ID == self.tribu.humains[0].ID:
                    self.tribu.step()
                self.absorbHuman()
                self.cueillir()
                if random() > self.p_dep:            
                    self.poursuite()

                    if self.premove():
                        self.move()
                        self.energie -= self.perteActive
            case 1:
                if(not self.alive):
                    return

                if self.ID == self.tribu.humains[0].ID:
                    self.tribu.step()
                self.absorbHuman()
                self.cueillir()
                if random() > self.p_dep:            
                    self.poursuite()
                    if self.premove():
                        self.move()
                        self.energie -= self.perteActive
            case 2:
                if(not self.alive):
                    return
                self.good_place()
                self.absorbHuman()
                self.cueillir()
                if random() > self.p_dep:            
                    self.poursuite()
                    if self.premove():
                        self.move()
                        self.energie -= self.perteActive
            case 3:
                if(not self.alive):
                    return
                if self.mission ==None or self.mission.complete:
                    if self.checkTribu():
                        self.retributionMission()
                    self.cueillir()
                    self.chopWood(True)
                    if random() > self.p_dep:   
                        if self.follchemDir:
                            self.go_back_home()
                        else :
                            self.addChemDir()
                        if self.premove():
                            self.move()
                            if(not self.alive):
                                return
                            self.energie -= self.perteActive
                else :
                    match self.mission.type:
                        case 0:
                            self.cueillir()
                            if random() > self.p_dep:            
                                self.missionFoodDep()
                                if self.premove():
                                    self.move()
                                    if(not self.alive):
                                        return
                                    self.energie -= self.perteActive
                        case 1:
                            self.cueillir()
                            if random() > self.p_dep:            
                                self.missionWoodDep()
                                self.chopWood()
                                if self.premove():
                                    self.move()
                                    if(not self.alive):
                                        return
                            self.energie -= self.perteActive
                    self.mission.step()
        self.starve()
        self.w.agentDirMap[self.x][self.y]=self.dir



visionPred= [[(0,-1),(0,-2),(1,-1),(1,-2),(-1,-1),(-1,-2),(-1,1),(-1,0),(1,0),(1,1)],[(2, 1), (2, 0), (2, -1), (1, 1), (1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, -1)]
]
dirChanger=1

class PredatorAgent(Agent):
    def __init__(self,x,y,w,par=None):
        super().__init__(x,y,w,2,parent=par)
        self.pertePassif=(100-self.hungres)//10
        self.perteActive=(110-self.strength)//10
        self.p_dep=self.swiftness/100
        self.p_repr=0.004
        self.dir=0
        self.maxEnergie=1500
        self.energie = self.maxEnergie
        self.w.agentMap[x][y]=2

    def premove(self):
        global dirChanger
        newx,newy = self.x,self.y
        match self.dir:
            case 0:
                newy=max(self.y-1,0)
            case 1:
                newx=min(self.x+1,self.w.dx-1)
            case 2:
                newy=min(self.y+1,self.w.dy-1)
            case 3:
                newx=max(self.x-1,0)

        next = self.w.forest.forest[newx][newy]
        if next in [1,2,3] or self.w.terrain.objectMap[newx][newy] in [5,2,7,8] or self.w.terrain.terrainMap[newx][newy] in [5,8] or self.w.agentMap[newx][newy] not in [0,1,3]  or self.w.meteo.tempMap[newx][newy]>=80:
            self.dir = (self.dir + dirChanger)%4
            if random() >= 0.75:
                dirChanger*=-1
                return False
            return self.premove()
        return True 
            
    def move(self):
        self.w.agentMap[self.x][self.y]=0
        match self.dir:
            case 0:
                self.y=max(self.y-1,0)
            case 1:
                self.x=min(self.x+1,self.w.dx-1)
            case 2:
                self.y=min(self.y+1,self.w.dy-1)
            case 3:
                self.x=max(self.x-1,0)
        if self.w.agentMap[self.x][self.y] == 1:
            self.manger()
        if self.w.agentMap[self.x][self.y] == 3:
            self.bagarre()
        if self.alive:
            self.w.agentMap[self.x][self.y] = 2
        
    def bagarre(self):
        for human in self.w.humanList:
            if human.x == self.x and human.y == self.y:
                human.chasser_pred()

    def manger(self):
        for prey in self.w.preyList:
            if prey.x == self.x and prey.y == self.y:
                prey.alive = False
        self.energie = min(self.energie+2500,self.maxEnergie)
    
    def starve(self):
        if self.energie <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0
    
    def poursuite(self):
        if self.dir>=2:
            mult=-1
        else:
            mult=1 
        
        print(self.energie)

        for (x,y) in visionPred[self.dir%2]:
            trueX,trueY=x*mult+self.x,y*mult+self.y

            if self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] == 1 or self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] == 3:
                self.dir=chose_dir_follow((self.x,self.y),(trueX,trueY))
                return

        if random()>= 0.6:
            self.dir =  randint(0, 3)



    def repr(self):
        if random() < self.p_repr :
            dir=[
                (self.x, self.y - 1),  # Case au-dessus
                (self.x, self.y + 1),  # Case en dessous
                (self.x - 1, self.y),  # Case à gauches
                (self.x + 1, self.y)   # Case à droite
            ]
            shuffle(dir)
            found=False
            for x,y in dir:
                if not (self.w.forest.forest[x][y] in [1,2,3] or self.w.terrain.objectMap[x][y] in [5,2] or self.w.terrain.terrainMap[x][y] in [5,8] or self.w.agentMap[x][y]!=0):
                    found=True
                    break
            if found:
                self.w.addPredator(PredatorAgent(x,y,self.w,self))
                self.energie-=10


    def step(self):
        if(not self.alive):
           return

        perteTemp=0
        if self.w.meteo.tempMap[self.x][self.y]>=25:
            perteTemp=(self.w.meteo.tempMap[self.x][self.y]-25)//3*(self.hotres/100)
        elif self.w.meteo.tempMap[self.x][self.y]<=15:
            perteTemp=(self.w.meteo.tempMap[self.x][self.y]+15)//3*(self.coldres/100)

        self.energie-=self.pertePassif+perteTemp

        self.repr()

        if random() > self.p_dep:            
            self.poursuite()

            if self.premove():
                self.move()
                if not self.alive:
                    return
                self.energie -= self.perteActive
            
        self.starve()

        self.w.agentDirMap[self.x][self.y]=self.dir


visionPrey= [[(0,-1),(0,-2),(1,-1),(1,-2),(-1,-1),(-1,-2),(-1,1),(-1,0),(1,0),(1,1)],[(-1, 0),(-2, 0),(-1, -1),(-2, -1),(1, 1),(2, 1),(-1, 1),(0, 1),(0, -1),(-1, -1)]]
dirChanger=1

class PreyAgent(Agent):
    def __init__(self,x,y,w,par=None):
        super().__init__(x,y,w,1,parent=par)
        self.pertePassif=(100-self.hungres)//10
        self.perteActive=(110-self.strength)//10
        self.p_dep=self.swiftness/100
        self.p_repr=0.004
        self.dir=0
        self.maxEnergie= 2000
        self.energie = self.maxEnergie
        self.w.agentMap[x][y]=1
    
    def premove(self):
        global dirChanger
        newx,newy = self.x,self.y
        match self.dir:
            case 0:
                newy=max(self.y-1,0)
            case 1:
                newx=min(self.x+1,self.w.dx-1)
            case 2:
                newy=min(self.y+1,self.w.dy-1)
            case 3:
                newx=max(self.x-1,0)

        next = self.w.forest.forest[newx][newy]
        if next in [1,2,3] or self.w.terrain.objectMap[newx][newy] in [5,2,7,8] or self.w.terrain.terrainMap[newx][newy] in [5,8] or self.w.agentMap[newx][newy] !=0  or self.w.meteo.tempMap[newx][newy]>=80:
            self.dir = (self.dir + dirChanger)%4
            if random() >= 0.75:
                dirChanger*=-1
                return False
            return self.premove()
        return True 
       
    def move(self):
        self.w.agentMap[self.x][self.y]=0
        match self.dir:
            case 0:
                self.y=max(self.y-1,0)
            case 1:
                self.x=min(self.x+1,self.w.dx-1)
            case 2:
                self.y=min(self.y+1,self.w.dy-1)
            case 3:
                self.x=max(self.x-1,0)
        self.w.agentMap[self.x][self.y] = 1

    def cueillir(self):
        directions = [
                (max(self.x-1, 0), self.y),    # Case à gauche
                (min(self.x+1, self.w.dx-1), self.y),  # Case à droite
                (self.x, max(self.y-1, 0)),    # Case en haut
                (self.x, min(self.y+1, self.w.dy-1))   # Case en bas
                ]
        if self.energie < self.maxEnergie:
            for _ in range(int((self.maxEnergie - self.energie) // 1000)):
                for dx, dy in directions:
                    if self.w.forest.fruit[dx][dy] > 0:
                        self.w.forest.fruit[dx][dy] -= 1
                        self.energie = min(self.energie + 1000, self.maxEnergie)
                        if self.energie >= self.maxEnergie:
                            return


    def starve(self):
        if self.energie <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0

    def fuite(self):
        if self.dir>=2:
            mult=-1
        else:
            mult=1

        for (x,y) in visionPrey[self.dir%2]:
            trueX,trueY=x*mult+self.x,y*mult+self.y

            if self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] in [2,3]:
                self.dir=(chose_dir_follow((self.x,self.y),(trueX,trueY))-2)%4
                return

        if random()>= 0.6:
            self.dir =  randint(0, 3)

    def repr(self):
        if random() < self.p_repr :
            dir=[
                (self.x, self.y - 1),  # Case au-dessus
                (self.x, self.y + 1),  # Case en dessous
                (self.x - 1, self.y),  # Case à gauches
                (self.x + 1, self.y)   # Case à droite
            ]
            shuffle(dir)
            found=False
            for x,y in dir:
                if not (self.w.forest.forest[x][y] in [1,2,3] or self.w.terrain.objectMap[x][y] in [5,2] or self.w.terrain.terrainMap[x][y] in [5,8] or self.w.agentMap[x][y]!=0):
                    found=True
                    break
            if found:
                self.w.addPrey(PreyAgent(x,y,self.w,self))
                self.energie-=10

    def step(self):
        if(not self.alive):
           return
        perteTemp=0
        if self.w.meteo.tempMap[self.x][self.y]>=25:
            perteTemp=(self.w.meteo.tempMap[self.x][self.y]-25)//3*(self.hotres/100)
        elif self.w.meteo.tempMap[self.x][self.y]<=15:
            perteTemp=(self.w.meteo.tempMap[self.x][self.y]+15)//3*(self.coldres/100)

        self.energie-=self.pertePassif+perteTemp

        self.repr()

        if random() > self.p_dep:            
            self.fuite()

            if self.premove():
                self.move()
                self.energie -= self.perteActive
        self.starve()
        self.w.agentDirMap[self.x][self.y]=self.dir

        
        
idT=0
class Tribu:
    def __init__(self,Humain,w):
        global idT
        self.w=w
        self.level = 0
        self.humains=[Humain]
        self.x = Humain.x
        self.y = Humain.y
        idT+=1
        self.humanID=Humain.ID
        self.ID=idT
        self.foodStock=0
        self.woodStock=0
        self.foodNeed=0
        self.woodNeed=0

    def absorbe(self,Tribu):
        for h in Tribu.humains:
            self.humains.append(h)
            h.tribu=self

    def passage3(self):
        self.level=3
        self.w.terrain.objectMap[self.x][self.y]=8

    def giveMission(self,human):
        foodStock=self.foodStock
        woodStock=self.woodStock

        for h in self.humains:
            if h.mission != None and h.alive:
                match h.mission.type:
                    case 0:
                        foodStock+=h.mission.obj
                    case 1:
                        woodStock+=h.mission.obj
        if self.woodNeed>self.foodNeed: #mission bois
            human.mission=Mission(1,30,human)
        else: #mission food
            human.mission=Mission(1,50,human)
    
    def takeDuty(self,mission):
        match mission.type:
            case 0:
                self.foodStock+=mission.obj
            case 1:
                self.woodStock+=mission.obj


    def step(self):
        self.humanID=self.humains[0].ID
        self.humains=[agent for agent in self.humains if agent.alive]

        match self.level:
            case 0:
                self.x = self.humains[0].x
                self.y = self.humains[0].y
                if len(self.humains)>1:
                    self.level=1
            case 1:
                self.x = self.humains[0].x
                self.y = self.humains[0].y
                if len(self.humains)>3:
                    self.level=2
            case 2:
                self.x = self.humains[0].x
                self.y = self.humains[0].y

            

class Mission:
    def __init__(self,type,units,human):
        self.type=type
        self.obj=units
        self.objnow=0
        self.complete=False
        self.human : Humain=human

    def step(self):
        match self.type:
            case 0:
                self.objnow=self.human.foodStock
            case 1:
                self.objnow=self.human.woodStock
            
        self.complete = self.objnow >=self.obj

    