from agent import Agent
from random import *
from bibAll import *

visionHum= [[(0,-1),(0,-2),(1,-1),(1,-2),(-1,-1),(-1,-2),(-1,1),(-1,0),(1,0),(1,1)],[(2, 1), (2, 0), (2, -1), (1, 1), (1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, -1)]
]

class Humain(Agent): #AgentID = 3
    
    def __init__(self):
        self.tribu = 0
        self.faim = 100
        self.role = 0
        self.nourriture = 0
        self.age = 0
        self.init()

    def init(self):
        self.tribu = Tribu(self)
        
    def starve(self):
        if self.faim <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0
    
    def premove(self):
        newx,newy = 0,0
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
        if next == 2 or next == 3 or self.w.terrain.objectMap[newx][newy] == 5:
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
        self.faim = min(self.faim+50,100)

    def poursuite(self):
        if self.dir>=2:
            mult=-1
        else:
            mult=1

        for (x,y) in visionHum[self.dir%2]:
            trueX,trueY=x*mult+self.x,y*mult+self.y

            if self.w.agentMap[max(min(trueX,self.w.dx-1),0)][max(min(trueY,self.w.dy-1),0)] == 1:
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

        if random()>=0.9:
            self.dir =  randint(0, 3)
    
    def chasser_pred(self):
        for pred in self.w.predList:
            if pred.x == self.x and pred.y == self.y:
                if min(self.force,pred.force)/max(self.force,pred.force) <= random():
                    if self.force >= pred.force:
                        pred.alive = False
                        self.faim = min(self.faim+50,100)
                    else:
                        self.alive = False
                        pred.faim = min(self.faim+25,100)


    def cueillir(self):
        if self.faim < 100:
            for x in range((100-self.faim)/10):
                if self.w.forest.fruit[max(self.x-1,0)][self.y] > 0:
                    self.w.forest.fruit[max(self.x-1,0)][self.y] -= 1
                    self.faim = min(self.faim+10,100)
                if self.w.forest.fruit[min(self.x+1,self.w.dx-1)][self.y]:
                    self.w.forest.fruit[min(self.x+1,self.w.dx-1)][self.y] -= 1
                    self.faim = min(self.faim+10,100)
                if self.w.forest.fruit[self.x][max(self.y-1,0)]:
                    self.w.forest.fruit[self.x][max(self.y-1,0)] -= 1
                    self.faim = min(self.faim+10,100)
                if self.w.forest.fruit[self.x][min(self.y+1,self.w.dy-1)]:
                    self.w.forest.fruit[self.x][min(self.y+1,self.w.dy-1)] -= 1
                    self.faim = min(self.faim+10,100)

    def starve(self):
        if self.faim <= 0:
            self.alive = False
            self.w.agentMap[self.x][self.y] = 0

    
    def step(self):
        if(not self.alive):
           return
        self.age += 1
        match self.tribu.level:
            case 0:
                self.poursuite()
                if not self.premove():
                    return
        
                self.move()

                self.faim -= 1
                self.starve()
                self.w.agentDirMap[self.x][self.y]=self.dir
                
        