import sys
import datetime
from random import *
from world import *
import pygame
from pygame.locals import *

tileTotalWidthOriginal = 164 
tileTotalHeightOriginal = 200
tileVisibleHeightOriginal = 64
assombrir=True
  
class Camera:
    def __init__(self,world,viewWidth=32,viewHeight=32,zoom=0.23,dir=0,pos=(0,0)):
        self.world=world
        self.viewWidth = viewWidth
        self.viewHeight = viewHeight 
        self.zoom = zoom
        self.dir=dir #0: N, 1: E, 2: S,3: O
        self.pos : tuple[int,int] =pos
        
    def move(self,vecMouv):
        a,b=self.pos
        aV,bV=vecMouv
        a+=aV
        b+=bV
        a = max(0, min(a, self.world.dx - self.viewWidth))
        b = max(0, min(b, self.world.dy - self.viewHeight))
        self.setPos((a,b))

    def setPos(self,pos):
        self.pos=pos

    def turnLeft(self):
        self.setDir((self.dir-1)%4)
    
    
    def turnRight(self):
        self.setDir((self.dir+1)%4)

    def setDir(self,dir):
        self.dir=dir

    def setViewWidth(self,viewWidth):
        self.viewWidth=viewWidth

    def setViewHeight(self,viewHeight):
        self.viewHeight=viewHeight

    def setZoom(self,zoom):
        self.zoom=zoom
    
        


class Game:
    def __init__(self,cameraW,screenWidth=1400, screenHeight=900,fps=20):
        self.screenWidth=screenWidth
        self.screenHeight=screenHeight
        self.camera : Camera=cameraW
        self.world=cameraW.world
        self.maxfps=fps
        self.tyleDirArr = [x[:] for x in [[0] * 4] * 10] #garde les texture pour les quatres dimensions des tiles
        self.agentDirArr = [x[:] for x in [[0] * 4] * 10] #garde les texture pour les quatres dimensions des agents
        self.objectDirArr = [x[:] for x in [[0] * 4] * 10] #garde les texture pour les quatres dimensions des objects
        self.it=0

    def init(self):
        global tileTotalWidth, tileTotalHeight, tileTotalWidthOriginal, tileTotalHeightOriginal, heightMultiplier, tileVisibleHeight
        pygame.init()
        #pygame.key.set_repeat(5,5)
        self.fpsClock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((self.screenWidth, self.screenHeight), DOUBLEBUF)
        pygame.display.set_caption('PeakWorld')
        tileTotalWidth = tileTotalWidthOriginal * self.camera.zoom # width of tile image, as stored in memory
        tileTotalHeight = tileTotalHeightOriginal * self.camera.zoom # height of tile image, as stored in memory
        tileVisibleHeight = tileVisibleHeightOriginal * self.camera.zoom # height "visible" part of the image, as stored in memory
        heightMultiplier = tileTotalHeight/10 # should be less than (or equal to) tileTotalHeight
        self.loadAll()



    def render(self):
        global assombrir
        if self.it%60==0:
            assombrir= not assombrir
        if self.it%60>=20:
            cd=True
        else:
            cd=False


        if assombrir:
            if cd:
                lumi=0
            else:
                lumi=1-(self.it%60)/20
        else:
            if cd:
                lumi=1
            else:
                lumi=(self.it%60)/20
        
        r=230*lumi
        g=230*lumi
        b=255*lumi

        pygame.draw.rect(self.screen, (r,g,b), (0, 0, self.screenWidth, self.screenHeight), 0) # overkill - can be optimized. (most sprites are already "naturally" overwritten)
        #pygame.display.update()


        match self.camera.dir:
            case 0:  # Nord
                start_x, end_x, step_x = 0, self.camera.viewWidth, 1
                start_y, end_y, step_y = 0, self.camera.viewHeight, 1
            case 1:  # Est
                start_x, end_x, step_x = 0, self.camera.viewWidth, 1
                start_y, end_y, step_y = self.camera.viewHeight - 1, -1, -1
            case 2:  # Sud
                start_x, end_x, step_x = self.camera.viewWidth - 1, -1, -1
                start_y, end_y, step_y = self.camera.viewHeight - 1, -1, -1
            case 3:  # Ouest
                start_x, end_x, step_x = self.camera.viewHeight - 1, -1, -1
                start_y, end_y, step_y = 0, self.camera.viewHeight, 1

        view_width = self.camera.viewWidth
        view_height = self.camera.viewHeight
        world_width = self.world.dx
        world_height = self.world.dy
        camera_pos_x, camera_pos_y = self.camera.pos


        #debugging

        # Itérer sur les tuiles dans la fenêtre de vue
        for x in range(start_x, end_x, step_x):
            for y in range(start_y, end_y, step_y):
                # Calculer les coordonnées mondiales de la tuile
                xTile = (camera_pos_x + x) % world_width
                yTile = (camera_pos_y + y) % world_height

                # Récupérer la hauteur de la tuile depuis la carte de hauteur
                height = self.world.terrain.heightMap[yTile][xTile] * heightMultiplier

                # Calculer les coordonnées d'écran pour rendre la tuile
                if step_x > 0:
                    x_mult = x
                else:
                    x_mult = view_width - 1 - x

                if step_y > 0:
                    y_mult = y
                else:
                    y_mult = view_height - 1 - y

                xScreen = 0.5 * self.screenWidth + x_mult * tileTotalWidth / 2 - y_mult * tileTotalWidth / 2
                yScreen = y_mult * tileVisibleHeight / 2 + x_mult * tileVisibleHeight / 2 -height
                        
              

                if self.world.terrain.terrainMap[yTile][xTile]>0:

                    h=self.world.terrain.heightMap[yTile][xTile]-self.world.terrain.heightMap[yTile][xTile]%3
                    
                    while h>=0:
                        self.screen.blit(self.tyleDirArr[ self.world.terrain.terrainMap[yTile][xTile] ][self.camera.dir] , (xScreen, yScreen+h*heightMultiplier)) # display terrain
                        h=h-3


                if self.world.terrain.snowMap[yTile][xTile]>0:
                    h=self.screen.blit(self.objectDirArr[4][self.camera.dir] , (xScreen, yScreen-3.2*heightMultiplier)) # display terrain
                
                if self.world.terrain.objectMap[yTile][xTile]>0:
                    h=self.screen.blit(self.objectDirArr[self.world.terrain.objectMap[yTile][xTile]][(self.camera.dir+self.world.terrain.objectMapDir[yTile][xTile])%4] , (xScreen, yScreen-3.2*heightMultiplier)) # display terrain

                if self.world.forest.forest[yTile][xTile] >0:
                    self.screen.blit(self.objectDirArr[min(self.world.forest.forest[yTile][xTile],3)][(self.camera.dir+self.world.forest.forestDir[yTile][xTile])%4],(xScreen,yScreen-heightMultiplier*4))
                
                if self.world.agentMap[yTile][xTile]>0:
                    self.screen.blit(self.agentDirArr[self.world.agentMap[yTile][xTile]][(self.camera.dir+self.world.agentDirMap[yTile][xTile])%4],(xScreen,yScreen-heightMultiplier*3.2))

               

        if self.world.meteo.state==1:
            for _ in range(100):
                x = random()*self.screenWidth
                y = random()*self.screenWidth
                pygame.draw.line(self.screen, (150, 150,255), (x, y), (x+10, y+20))

        
        elif self.world.meteo.state==2:
            for _ in range(100):
                x = random()*self.screenWidth
                y = random()*self.screenWidth
                pygame.draw.line(self.screen, (255, 255,255), (x, y), (x+(int)(random()*5)+2, y + 10))
        return

    def loadImage(self,path):
        global tileTotalWidthOriginal,tileTotalHeightOriginal
        image = pygame.image.load(path).convert_alpha()
        image = pygame.transform.scale(image, (int(tileTotalWidthOriginal*self.camera.zoom), int(tileTotalHeightOriginal*self.camera.zoom)))
        return image

    def loadImageDir(self,pathN,pathE,pathS,pathO,type,typeID): #type 0:tiles, 1:agents, 2:objects
        if type==0:
            self.tyleDirArr[typeID][0]= self.loadImage(pathN)
            self.tyleDirArr[typeID][1]= self.loadImage(pathE)
            self.tyleDirArr[typeID][2]= self.loadImage(pathS)
            self.tyleDirArr[typeID][3]= self.loadImage(pathO)
        elif type==1:
            self.agentDirArr[typeID][0]= self.loadImage(pathN)
            self.agentDirArr[typeID][1]= self.loadImage(pathE)
            self.agentDirArr[typeID][2]= self.loadImage(pathS)
            self.agentDirArr[typeID][3]= self.loadImage(pathO)
        else:
            self.objectDirArr[typeID][0]= self.loadImage(pathN)
            self.objectDirArr[typeID][1]= self.loadImage(pathE)
            self.objectDirArr[typeID][2]= self.loadImage(pathS)
            self.objectDirArr[typeID][3]= self.loadImage(pathO)

           
    def loadAll(self):
        self.loadImageDir('gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_block_W.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_block_W.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_block_W.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_block_W.png',0,1)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/dirt_center_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/dirt_center_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/dirt_center_S.png','gtaSIX/assets/kenney_sketch-desert/Tiles/dirt_center_W.png',0,2)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/grass_center_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/grass_center_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/grass_center_S.png','gtaSIX/assets/kenney_sketch-desert/Tiles/grass_center_W.png',0,3)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_dark_block_E.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_dark_block_E.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_dark_block_E.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_dark_block_E.png',0,4)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/water_dark_center_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/water_dark_center_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/water_dark_center_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/water_dark_center_E.png',0,5)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/rock_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/rock_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/rock_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/rock_N.png',0,6)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_swamp_block_E.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_swamp_block_E.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_swamp_block_E.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/grass_swamp_block_E.png',0,7)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/water_swamp_center_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/water_swamp_center_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/water_swamp_center_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/water_swamp_center_E.png',0,8)

        self.loadImageDir('gtaSIX/assets/kenney_sketch-town-expansion/Tiles/tree_pine_N.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/tree_pine_E.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/tree_pine_S.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/tree_pine_W.png',2,1)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-town/Tiles/structure_arch_N.png','gtaSIX/assets/kenney_sketch-town/Tiles/structure_arch_N.png','gtaSIX/assets/kenney_sketch-town/Tiles/structure_arch_N.png','gtaSIX/assets/kenney_sketch-town/Tiles/structure_arch_W.png',2,2)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/dome_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/dome_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/dome_S.png','gtaSIX/assets/kenney_sketch-desert/Tiles/dome_W.png',2,3)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/snow_low_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/snow_low_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/snow_low_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/snow_low_N.png',2,4)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/rocks_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/rocks_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/rocks_S.png','gtaSIX/assets/kenney_sketch-desert/Tiles/rocks_W.png',2,5)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-town-expansion/Tiles/furrow_crop_N.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/furrow_crop_E.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/furrow_crop_S.png','gtaSIX/assets/kenney_sketch-town-expansion/Tiles/furrow_crop_W.png',2,6) 
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/tree_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/tree_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/tree_S.png','gtaSIX/assets/kenney_sketch-desert/Tiles/tree_W.png',2,7)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/structure_tent_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/structure_tent_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/structure_tent_S.png','gtaSIX/assets/kenney_sketch-desert/Tiles/structure_tent_W.png',2,8)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/building_dark_sides_windows_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/building_dark_sides_windows_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/building_dark_sides_windows_S.png',"gtaSIX/assets/kenney_sketch-desert/Tiles/building_dark_sides_windows_W.png",2,9)





        self.loadImageDir('gtaSIX/assets/kenney_sketch-town/Tiles/castle_towerGreen_N.png','gtaSIX/assets/kenney_sketch-town/Tiles/castle_towerGreen_E.png','gtaSIX/assets/kenney_sketch-town/Tiles/castle_towerGreen_S.png','gtaSIX/assets/kenney_sketch-town/Tiles/castle_towerGreen_W.png',1,1)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-town/Tiles/castle_towerPurple_N.png','gtaSIX/assets/kenney_sketch-town/Tiles/castle_towerPurple_E.png','gtaSIX/assets/kenney_sketch-town/Tiles/castle_towerPurple_S.png','gtaSIX/assets/kenney_sketch-town/Tiles/castle_towerPurple_W.png',1,2)
        self.loadImageDir('gtaSIX/assets/kenney_sketch-desert/Tiles/building_dark_sides_windows_N.png','gtaSIX/assets/kenney_sketch-desert/Tiles/building_dark_sides_windows_E.png','gtaSIX/assets/kenney_sketch-desert/Tiles/building_dark_sides_windows_S.png',"gtaSIX/assets/kenney_sketch-desert/Tiles/building_dark_sides_windows_W.png",1,3)
    
    
    def stepGame(self):
        self.render()
        self.world.step(self.it)
        self.it+=1

        self.event()


        pygame.display.flip()
        self.fpsClock.tick(self.maxfps)

    def event(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                self.quit()
            if event.type == KEYUP:
                if event.key == K_ESCAPE:
                    self.camera.turnRight()
                elif event.key == K_UP:
                    self.camera.move((1,0))
                elif event.key == K_DOWN:
                    self.camera.move((-1,0))
                elif event.key == K_LEFT:
                    self.camera.move((0,-1))
                elif event.key == K_RIGHT:
                    self.camera.move((0,1))
                elif event.key == pygame.K_z:
                    self.camera.viewHeight-=2
                    self.camera.viewWidth-=2
                elif event.key == pygame.K_s:
                    self.camera.viewHeight+=2
                    self.camera.viewWidth+=2


    def quit(self):
        pygame.quit()
        sys.exit()


        