from agent import Agent
from random import *
from bibAll import *


visionPred= [[(0,-1),(0,-2),(1,-1),(1,-2),(-1,-1),(-1,-2),(-1,1),(-1,0),(1,0),(1,1)],[(2, 1), (2, 0), (2, -1), (1, 1), (1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, -1)]
]


class PredatorAgent(Agent):
    def __init__(self,x,y,w,par=None):
        super().__init__(x,y,w,2,parent=par)
        self.p_repr=0.005
        self.p_dep=0.80
        self.hunger=5
        self.dir=0
        self.energie = 100
        self.w.agentMap[x][y]=2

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
        if next in [1,2,3] or self.w.terrain.objectMap[newx][newy] in [5,2] or self.w.terrain.terrainMap[newx][newy] in [5,8] or  self.w.agentMap[newx][newy] not in [0,1,3]:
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
            self.manger()
        if self.w.agentMap[self.x][self.y] == 1:
            self.bagarre()
        self.w.agentMap[self.x][self.y] = 2
        
    def bagarre(self):
        for human in self.w.humanList:
            if human.x == self.x and human.y == self.y:
                human.chasser_pred()

    def manger(self):
        for prey in self.w.preyList:
            if prey.x == self.x and prey.y == self.y:
                prey.alive = False
        self.energie = min(self.energie+50,100)
    
    def starve(self):
        if self.energie <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0
    
    def poursuite(self):
        if self.dir>=2:
            mult=-1
        else:
            mult=1

        for (x,y) in visionPred[self.dir%2]:
            trueX,trueY=x*mult+self.x,y*mult+self.y

            if self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] == 1 or self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] == 3:
                self.dir=chose_dir_follow((self.x,self.y),(trueX,trueY))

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
                if not (self.w.forest.forest[x][y] in [2,3] or self.w.terrain.objectMap[x][y] in [5,2] or self.w.terrain.terrainMap[x][y] in [5,8] or self.w.agentMap[x][y]!=0):
                    found=True
                    break
            if found:
                self.w.addPredator(PredatorAgent(x,y,self.w,self))
                self.energie-=10


    def step(self):
        if(not self.alive):
           return
        
        self.repr()

        if random() > self.p_dep:            
            self.poursuite()

            if self.premove():
                self.move()
                if not self.alive:
                    return
                self.energie -= self.hunger
            
        self.starve()
        self.w.agentDirMap[self.x][self.y]=self.dir