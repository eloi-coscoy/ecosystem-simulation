from math import *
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
    