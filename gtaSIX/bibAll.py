from math import *
import noise
import numpy as np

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

def dist_quatre_cases(p1,dir,p2):
    match dir:
        case 0:
            distFuite1=calcul_distance((p1[0],p1[1]+1),(p2[0],p2[1])) #behind
            distFuite2=calcul_distance((p1[0]+1,p1[1]),(p2[0],p2[1])) #right
            distFuite3=calcul_distance((p1[0],p1[1]-1),(p2[0],p2[1])) #forward
            distFuite4=calcul_distance((p1[0]-1,p1[1]),(p2[0],p2[1])) #left
        case 1:
            distFuite1=calcul_distance((p1[0]+1,p1[1]),(p2[0],p2[1])) #behind
            distFuite2=calcul_distance((p1[0],p1[1]-1),(p2[0],p2[1])) #right
            distFuite3=calcul_distance((p1[0]-1,p1[1]),(p2[0],p2[1])) #forward
            distFuite4=calcul_distance((p1[0],p1[1]+1),(p2[0],p2[1])) #left
        case 2:
            distFuite1=calcul_distance((p1[0],p1[1]-1),(p2[0],p2[1])) #behind
            distFuite2=calcul_distance((p1[0]-1,p1[1]),(p2[0],p2[1])) #right
            distFuite3=calcul_distance((p1[0],p1[1]+1),(p2[0],p2[1])) #forward
            distFuite4=calcul_distance((p1[0]+1,p1[1]),(p2[0],p2[1])) #left
        case 3:
            distFuite1=calcul_distance((p1[0]-1,p1[1]),(p2[0],p2[1])) #behind
            distFuite2=calcul_distance((p1[0],p1[1]+1),(p2[0],p2[1])) #right
            distFuite3=calcul_distance((p1[0]+1,p1[1]),(p2[0],p2[1])) #forward
            distFuite4=calcul_distance((p1[0],p1[1]-1),(p2[0],p2[1])) #left
    return distFuite1,distFuite2,distFuite3,distFuite4
    
