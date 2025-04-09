
from world import *
from feudeforet import *
from renderer import *

world=World(100,100,78890,nbBiome=12,tailleMin=15)
camera=Camera(world,viewHeight=100,viewWidth=100,zoom=0.1,dir=0)
game=Game(camera,screenWidth=1000,screenHeight=700)


# Configuration de la visualisation

game.init()


while True:
    game.stepGame()
