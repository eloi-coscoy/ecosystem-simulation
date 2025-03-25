
from world import *
from feudeforet import *
from agent import *
from renderer import *
from PreyAgent import *
from PredatorAgent import *

world=World(50,50,129042,nbBiome=12,tailleMin=15)
camera=Camera(world,viewHeight=50,viewWidth=50,zoom=0.2,dir=3)
game=Game(camera,screenWidth=1000,screenHeight=700)

world.addPrey(PreyAgent(19,19,world))

world.addPredator(PredatorAgent(20,20,world))

game.init()
while True:
    game.stepGame()


