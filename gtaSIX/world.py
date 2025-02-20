
import sys
import datetime
from random import *
import math
import time

import pygame
from pygame.locals import *

#Dimensions du monde

worldWidth = 100
worldHeight = 100
altMax = 100


world = [[0 for i in range(worldWidth)] for j in range(worldHeight)]
