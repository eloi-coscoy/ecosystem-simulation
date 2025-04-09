
from world import *
from feudeforet import *
from renderer import *
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

world=World(100,100,6733,nbBiome=12,tailleMin=15)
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


fig, ax = plt.subplots()
ax.set_xlim(0, 100)
ax.set_ylim(0, 40)
line, = ax.plot([], [], lw=2)

def init():
    line.set_data([], [])
    return line,

temp_history=[]

def update(frame):
    game.stepGame()

    temp_history.append(world.meteo.temp)
    x = range(len(temp_history))
    y = temp_history
    line.set_data(x,y)
    ax.set_xlim(0, max(x))
    ax.set_ylim(min(temp_history), max(temp_history))

    return line

ani = FuncAnimation(fig, update, init_func=init, frames=200, interval=50, blit=False)

plt.xlabel('Tick')
plt.ylabel('Temperature')
plt.title('Animation de la Température')
plt.show()

