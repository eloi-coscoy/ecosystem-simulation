from agent import Agent
from random import *
from bibAll import *


visionPred= [[(0,-1),(0,-2),(1,-1),(1,-2),(-1,-1),(-1,-2),(-1,1),(-1,0),(1,0),(1,1)],[(2, 1), (2, 0), (2, -1), (1, 1), (1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, -1)]
]


class PredatorAgent(Agent):
    def __init__(self,x,y,w):
        super().__init__(x,y,w,2)
        self.p_repr=0.2
        self.faim = 100
        self.p_dep=0.80
        self.dir=0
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
        if next in [2,3] or self.w.terrain.objectMap[newx][newy] in [5,2] or self.w.terrain.terrainMap[newx][newy] in [5,8]:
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
        self.w.agentMap[self.x][self.y] = 2
        

    def manger(self):
        for prey in self.w.preyList:
            if prey.x == self.x and prey.y == self.y:
                prey.alive = False
        self.faim = min(self.faim+50,100)
    
    def starve(self):
        if self.faim <= 0:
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
                distPoursuite1,distPoursuite2,distPoursuite3,distPoursuite4=dist_quatre_cases((self.x,self.y),self.dir,(trueX,trueY)) #behind,right,forward,left

                if distPoursuite4 <= distPoursuite2 and distPoursuite4 <= distPoursuite3:
                    # Maintain current direction
                     return  
                elif distPoursuite2 <= distPoursuite4 and distPoursuite2 <= distPoursuite3:
                    # Turn right
                    self.dir = (self.dir + 3) % 4
                    return
                else:
                    # Turn left
                    self.dir = (self.dir + 1) % 4
                    return

        self.dir =  randint(0, 3)



    def repr(self):
        if random() < self.p_repr :
            return

    def step(self):
        if(not self.alive):
           return
        
        self.repr()

        if random() < self.p_dep:
            return
        self.poursuite()
        if not self.premove():
            return
        
        self.move()

        self.faim -= 1
        self.starve()
        self.w.agentDirMap[self.x][self.y]=self.dir
