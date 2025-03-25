
from world import *
from feudeforet import *
from agent import *
from renderer import *
from PreyAgent import *
from PredatorAgent import *

world=World(100,100,8776,nbBiome=12,tailleMin=15)
camera=Camera(world,viewHeight=100,viewWidth=100,zoom=0.1,dir=3)
game=Game(camera,screenWidth=1000,screenHeight=700)

world.addPrey(PreyAgent(30,30,world))

world.addPredator(PredatorAgent(31,31,world))

game.init()
while True:
    game.stepGame()


