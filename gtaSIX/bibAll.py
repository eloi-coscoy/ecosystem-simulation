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

