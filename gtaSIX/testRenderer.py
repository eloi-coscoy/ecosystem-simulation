
from world import *
from feudeforet import *
from agent import *
from renderer import *

world=World(32,32)
camera=Camera(world,dir=2,viewHeight=32,viewWidth=32)
game=Game(camera)

world.heightMap[0][2]=1
game.init()
while True:
    game.stepGame()