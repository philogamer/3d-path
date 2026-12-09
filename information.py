import pygame
import random
import math
pygame.init()
pygame.mixer.init()
pygame.font.init()
screen=pygame.display.set_mode((1470,690))
transparentscreen=pygame.Surface((1470,690), pygame.SRCALPHA)


def drawcube(position):
    k=0.5
    angle=45
    length=30
    z_x=-k * math.cos(math.radians(angle))
    z_y=k * math.sin(math.radians(angle))
    d=pygame.Vector2(z_x*length,z_y*length)
    
    color=(0,255,0)
    pos=[]
    pos.append(pygame.Vector2(0,0))
    pos.append(pygame.Vector2(length,0))
    pos.append(pygame.Vector2(0,length))
    pos.append(pygame.Vector2(length,length))
    pos.append(pygame.Vector2(pos[0]-d))
    pos.append(pygame.Vector2(pos[1]-d))
    pos.append(pygame.Vector2(pos[2]-d))
    pos.append(pygame.Vector2(pos[3]-d))
    
    #  4--5
    # 0--1|
    # |6-|7
    # 2--3
    mid=pygame.Vector2(720,330)
    locate=pygame.Vector2(0,0)
    locate.x=position.x*length+position.z*length*z_x
    locate.y=-position.y*length+position.z*length*z_y
    for i in pos:
        i+=locate+mid
    pygame.draw.polygon(screen,color,(pos[0],pos[1],pos[3],pos[2]),5)
    pygame.draw.polygon(screen,color,(pos[0],pos[1],pos[5],pos[4]),5)
    pygame.draw.polygon(screen,color,(pos[4],pos[5],pos[7],pos[6]),5)
    pygame.draw.polygon(screen,color,(pos[2],pos[3],pos[7],pos[6]),5)
def drawcubepath(position):
    k=0.5
    angle=45
    length=30
    z_x=-k * math.cos(math.radians(angle))
    z_y=k * math.sin(math.radians(angle))
    d=pygame.Vector2(z_x*length,z_y*length)
    
    
    pos=[]
    pos.append(pygame.Vector2(0,0))
    pos.append(pygame.Vector2(length,0))
    pos.append(pygame.Vector2(0,length))
    pos.append(pygame.Vector2(length,length))
    pos.append(pygame.Vector2(pos[0]-d))
    pos.append(pygame.Vector2(pos[1]-d))
    pos.append(pygame.Vector2(pos[3]-d))
    
    #  4--5
    # 0--1|
    # | -|6
    # 2--3
    mid=pygame.Vector2(720,330)
    locate=pygame.Vector2(0,0)
    locate.x=position.x*length+position.z*length*z_x
    locate.y=-position.y*length+position.z*length*z_y
    for i in pos:
        i+=locate+mid
    pygame.draw.polygon(screen,(80,80,80),(pos[0],pos[1],pos[3],pos[2]))
    pygame.draw.polygon(screen,(70,70,70),(pos[0],pos[1],pos[5],pos[4]))
    pygame.draw.polygon(screen,(60,60,60),(pos[1],pos[3],pos[6],pos[5]))
    pygame.draw.polygon(screen,(0,0,250),(pos[0],pos[1],pos[3],pos[2]),1)
    pygame.draw.polygon(screen,(0,0,250),(pos[0],pos[1],pos[5],pos[4]),1)
    pygame.draw.polygon(screen,(0,0,250),(pos[1],pos[3],pos[6],pos[5]),1)


class Constore:
    def __init__(self):
        self.rendermap=True
class Mapstore:
    def __init__(self):
        self.objects=[(0,0,-2),(0,0,-1),(0,0,0),(0,1,0),(1,0,0),(0,0,1),(0,0,2)]
        #self.objects=[(0,1,0)]#test
        self.blocks=[]
        self.front_blocks=[]
        self.back_blocks=[]
        self.player=Player()
        self.moveable=[]
        
        
class Player:
    def __init__(self):
        self.position=pygame.Vector3(0,1,1)
        self.move_cooldown=0.1
    def draw(self):
        drawcube(self.position)

class Path:
    def __init__(self,position):
        self.position=position
        self.block_able_horizontal=[]#right
        self.block_able_vertical=[]#up
        self.block_able_side=[]#clock
        self.is_on=pygame.Vector3(0,0,0)
    def draw(self):
        drawcubepath(self.position)