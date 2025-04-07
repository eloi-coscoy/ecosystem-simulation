
from world import *
from feudeforet import *
from renderer import *
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

world=World(100,100,7128,nbBiome=12,tailleMin=15)
camera=Camera(world,viewHeight=100,viewWidth=100,zoom=0.1,dir=0)
game=Game(camera,screenWidth=1000,screenHeight=700)

human=Humain(40,40,world)
human2=Humain(40,40,world)
world.addHuman(human)

world.addHuman(human2)
world.addHuman(Humain(40,40,world))
world.addHuman(Humain(40,40,world))

world.addPredator(PredatorAgent(40,40,world))

# Configuration de la visualisation

game.init()

while True:
    game.stepGame()


