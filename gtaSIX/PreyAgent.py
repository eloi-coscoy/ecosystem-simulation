from agent import Agent
from random import *
from bibAll import *

visionPrey= [[(0,-1),(0,-2),(1,-1),(1,-2),(-1,-1),(-1,-2),(-1,1),(-1,0),(1,0),(1,1)],[(-1, 0),(-2, 0),(-1, -1),(-2, -1),(1, 1),(2, 1),(-1, 1),(0, 1),(0, -1),(-1, -1)]]

class PreyAgent(Agent):
    def __init__(self,x,y,w):
        super().__init__(x,y,w,1)
        self.p_repr=0.2
        self.p_dep=0.80
        self.dir=0
        self.faim = 100
        self.w.agentMap[x][y]=1
    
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
            print(self.x,self.y,newx,newy)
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
        self.w.agentMap[self.x][self.y] = 1

    def starve(self):
        if self.faim <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0

    def fuite(self):
        if self.dir>=2:
            mult=-1
        else:
            mult=1

        for (x,y) in visionPrey[self.dir%2]:
            trueX,trueY=x*mult+self.x,y*mult+self.y

            if self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] == 2:
                distFuite1,distFuite2,distFuite3,distFuite4=dist_quatre_cases((self.x,self.y),self.dir,(trueX,trueY)) #calcul des distances entre les blocs de fuite et le bloc danger
                if distFuite1 >= distFuite2 and distFuite1 >= distFuite4:
                    # Turn around
                    self.dir = (self.dir + 2) % 4
                    return
                elif distFuite2 >= distFuite1 and distFuite2 >= distFuite4:
                    # Turn right
                    self.dir = (self.dir + 1) % 4
                    return
                else:
                    # Turn left
                    self.dir = (self.dir + 3) % 4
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
        
        self.fuite()

        if not self.premove():
            return
        self.move()

        
        self.faim -= 2
        self.w.agentDirMap[self.x][self.y]=self.dir

        