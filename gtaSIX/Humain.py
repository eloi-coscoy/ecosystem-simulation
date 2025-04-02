from agent import Agent
from random import *
from bibAll import *
from Tribu import *

visionHum= [[(0,-1),(0,-2),(1,-1),(1,-2),(-1,-1),(-1,-2),(-1,1),(-1,0),(1,0),(1,1)],[(2, 1), (2, 0), (2, -1), (1, 1), (1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, -1)]
]


id=0
class Humain(Agent): #AgentID = 3
    
    def __init__(self,x,y,w,par=None):
        global id
        super().__init__(x,y,w,3,parent=par)
        self.p_repr=0.2
        self.p_dep=0.80
        self.hunger=0
        self.dir=0
        self.energie = 100
        self.w.agentMap[x][y]=3
        id+=1
        self.ID=id

        self.init()

    def init(self):
        self.tribu = Tribu(self)
        
    def starve(self):
        if self.energie <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0
    
    def premove(self):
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
        if next in [1,2,3] or self.w.terrain.objectMap[newx][newy] in [5,2] or self.w.terrain.terrainMap[newx][newy] in [5,8] or self.w.agentMap[newx][newy]!=0:
            self.dir = (self.dir + 1)%4
            if random() >= 0.75:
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

    def chasser_prey(self):
        for prey in self.w.preyList:
            if prey.x == self.x and prey.y == self.y:
                prey.alive = False
        self.energie = min(self.energie+50,100)

    def poursuite(self):
        if self.dir>=2:
            mult=-1
        else:
            mult=1

        for (x,y) in visionHum[self.dir%2]:
            trueX,trueY=x*mult+self.x,y*mult+self.y

            if self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] in [1,2]:
                self.dir=chose_dir_follow((self.x,self.y),(trueX,trueY))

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
        print('in')
        for pred in self.w.predList:
            if pred.alive and pred.x == self.x and pred.y == self.y:
                if min(self.force,pred.force)/max(self.force,pred.force) <= random():
                    if self.force >= pred.force:
                        pred.alive = False
                        self.energie = min(self.energie+50,100)
                    else:
                        self.alive = False
                        pred.energie = min(self.energie+25,100)


    def cueillir(self):
        if self.energie < 100:
            directions = [
                (max(self.x-1, 0), self.y),    # Case à gauche
                (min(self.x+1, self.w.dx-1), self.y),  # Case à droite
                (self.x, max(self.y-1, 0)),    # Case en haut
                (self.x, min(self.y+1, self.w.dy-1))   # Case en bas
            ]

            for _ in range((100 - self.energie) // 10):
                for dx, dy in directions:
                    if self.w.forest.fruit[dx][dy] > 0:
                        self.w.forest.fruit[dx][dy] -= 1
                        self.energie = min(self.energie + 10, 100)
                        if self.energie >= 100:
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
    
    def step(self):
        if(not self.alive):
           return
        self.tribu.step()
        match self.tribu.level:
            case 0:
                if(not self.alive):
                    return

                self.absorbHuman()
                self.cueillir()
                if random() > self.p_dep:            
                    self.poursuite()

                    if self.premove():
                        self.move()
                        self.energie -= self.hunger
                self.starve()
                self.w.agentDirMap[self.x][self.y]=self.dir
            case 1:
                if(not self.alive):
                    return

                self.absorbHuman()
                self.cueillir()
                if random() > self.p_dep:            
                    self.poursuite()
                    if self.premove():
                        self.move()
                        self.energie -= self.hunger
                self.starve()
                self.w.agentDirMap[self.x][self.y]=self.dir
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
                        self.energie -= self.hunger
                self.starve()
                self.w.agentDirMap[self.x][self.y]=self.dir
            case 3:
                if(not self.alive):
                    return

                self.absorbHuman()
                self.cueillir()
                if random() > self.p_dep:            
                    self.poursuite()
                    if self.premove():
                        self.move()
                        self.energie -= self.hunger
                self.starve()
                self.w.agentDirMap[self.x][self.y]=self.dir
        