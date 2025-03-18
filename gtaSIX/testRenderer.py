
from world import *
from feudeforet import *
from agent import *
from renderer import *
from PreyAgent import *
from PredatorAgent import *

world=World(40,40)
camera=Camera(world,dir=2,viewHeight=40,viewWidth=40)
game=Game(camera,screenWidth=900,screenHeight=600)

world.addPrey(PreyAgent(19,19,world))

world.addPredator(PredatorAgent(20,20,world))

world.heightMap[0][0]=3
game.init()
while True:
    game.stepGame()