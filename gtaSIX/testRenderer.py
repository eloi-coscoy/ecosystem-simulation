
from world import *
from feudeforet import *
from agent import *
from renderer import *
from PreyAgent import *
from PredatorAgent import *

world=World(32,32)
camera=Camera(world,dir=2,viewHeight=32,viewWidth=32)
game=Game(camera,screenWidth=900,screenHeight=600)

world.addPrey(PreyAgent(0,0,world))
world.addPrey(PreyAgent(1,0,world))
world.addPrey(PreyAgent(4,0,world))
world.addPrey(PreyAgent(23,2,world))

world.addPredator(PredatorAgent(10,10,world))
world.heightMap[0][2]=1
game.init()
while True:
    game.stepGame()
    print(world.meteo.state)
    print(world.forest.pFire)