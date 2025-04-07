from math import *
import noise
import numpy as np
from random import *

def generate_perlin_noise_2d(shape, res, min_alt, max_alt,pers=0.4,oct=6,lac=2.,repeat=1024):
    def scale(x, min_val, max_val, a, b):
        return (b - a) * ((x - min_val) / (max_val - min_val)) + a

    noise_map = np.zeros(shape)
    for i in range(shape[0]):
        for j in range(shape[1]):
            noise_map[i][j] = noise.pnoise2(i / res,
                                            j / res,
                                            octaves=oct,
                                            persistence=pers,
                                            lacunarity=lac,
                                            repeatx=repeat,
                                            repeaty=repeat,
                                            base=0)

    # Échelle les valeurs de bruit entre min_alt et max_alt
    noise_map = scale(noise_map, noise_map.min(), noise_map.max(), min_alt, max_alt)
    return noise_map


def calcul_distance(p1,p2):
    return sqrt((p2[0]-p1[0])**2+(p2[1]-p1[1])**2)

    
def chose_dir_follow(p1, p2):
    Su = calcul_distance((p1[0], p1[1] + 1), (p2[0], p2[1]))  # Derrière
    Es = calcul_distance((p1[0] + 1, p1[1]), (p2[0], p2[1]))  # À droite
    No = calcul_distance((p1[0], p1[1] - 1), (p2[0], p2[1]))  # Devant
    We = calcul_distance((p1[0] - 1, p1[1]), (p2[0], p2[1]))  # À gauche

    tab = [No, Es, Su, We]

    min_dist = tab[0]
    mini = 0
    for i, dist in enumerate(tab):
        if dist < min_dist: 
            min_dist = dist
            mini = i

    return mini

def distance(point1, point2):
    return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])

def is_collision(point, obstacles):
    return obstacles[point[0]][point[1]]

def rrt(start, goal, grid_size, obstacles, max_iter=10000, step_size=1):
    if start==goal:
        return [start]
    tree = [start]
    parent = {start: None}
    goal_reached=False
    pirate=False
    for j in range(max_iter):
        if random() > 0.95:
            rand_point = goal
        else:
            rand_point = (randint(0, grid_size[0]-1), randint(0, grid_size[1]-1))
            
        nearest_node = min(tree, key=lambda p: distance(p, rand_point))

        dx = rand_point[0] - nearest_node[0]
        dy = rand_point[1] - nearest_node[1]

        # Choose the direction with the largest component
        if abs(dx) > abs(dy):
            new_point = (nearest_node[0] + step_size * (1 if dx > 0 else -1), nearest_node[1])
        else:
            new_point = (nearest_node[0], nearest_node[1] + step_size * (1 if dy > 0 else -1))

        # Check for collision
        if not is_collision(new_point, obstacles) and 0 <= new_point[0] < grid_size[0] and 0 <= new_point[1] < grid_size[1] and new_point not in tree:
            if new_point!=goal:
                tree.append(new_point)
                parent[new_point] = nearest_node

                # Check if goal is reached
                if distance(new_point, goal) == step_size:
                    parent[goal] = new_point
                    goal_reached = True
                    break
            else:
                pirate = True
                goal_reached = True
                break

    # Retrieve path if goal is reached
    if goal_reached:
        path = []
        current = goal
        k=0
        while current is not None and k<300:
            path.append(current)
            current = parent.get(current)
            k+=1
        if k==300:
            return None
        if pirate:
            path.append(start)
        return path[::-1]
    else:
        return None  # Indicate that no path was found



def traduce_to_dir(path):
    if not path :
        return None
    pathDir=[]
    nowpos=path[0]
    for i in path[1:]:
        dif=i[0]-nowpos[0],i[1]-nowpos[1]
        if dif==(0,1):
            dir= 1
        elif dif==(0,-1):
            dir= 3
        elif dif==(1,0):
            dir=2
        else :
            dir=0
        pathDir.append(dir)
        nowpos=i
    return pathDir[::-1]

