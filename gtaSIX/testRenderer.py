
from world import *
from feudeforet import *
from renderer import *
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

world=World(100,100,78890,nbBiome=12,tailleMin=15)
camera=Camera(world,viewHeight=100,viewWidth=100,zoom=0.1,dir=0)
game=Game(camera,screenWidth=1000,screenHeight=700,fps=1000)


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

    
    sum=0
    for h in world.agentList:
        sum+=h.swiftness

    temp_history.append(sum/len(world.agentList))
    x = range(len(temp_history))
    y = temp_history
    line.set_data(x,y)
    ax.set_xlim(0, max(x))
    ax.set_ylim(min(temp_history), max(temp_history))

    return line

ani = FuncAnimation(fig, update, init_func=init, frames=200, interval=50, blit=False)

plt.xlabel('Tick')
plt.ylabel('Temperature')
plt.title('Résistance a la chaleur')
plt.show()

