
from world import *
from feudeforet import *
from agent import *
from renderer import *
from PreyAgent import *
from PredatorAgent import *

world=World(40,40)
camera=Camera(world,dir=2,viewHeight=40,viewWidth=40)
game=Game(camera,screenWidth=900,screenHeight=600)

world.addPrey(PreyAgent(0,0,world))
world.addPrey(PreyAgent(1,0,world))
world.addPrey(PreyAgent(4,0,world))
world.addPrey(PreyAgent(10,2,world))

world.addPredator(PredatorAgent(10,10,world))
world.heightMap[0][0]=3
game.init()
while True:
    print(camera.pos)
    game.stepGame()