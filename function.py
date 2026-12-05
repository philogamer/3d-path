import pygame
import random
import math
from information import *
pygame.init()
pygame.mixer.init()
pygame.font.init()

def write(text,font,color,position,screen):
    screen.blit(font.render(text,True,color),position)


def drawgame(msto):
    screen.fill((0,0,0))
    for i in msto.objects:
        a=pygame.Vector3(i)
        drawcubepath(a)
    msto.player.draw()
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
    locate.y=position.y*length+position.z*length*z_y
    for i in pos:
        i+=locate+mid
    pygame.draw.polygon(screen,(80,80,80),(pos[0],pos[1],pos[3],pos[2]))
    pygame.draw.polygon(screen,(70,70,70),(pos[0],pos[1],pos[5],pos[4]))
    pygame.draw.polygon(screen,(60,60,60),(pos[1],pos[3],pos[6],pos[5]))