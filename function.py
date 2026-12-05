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
        drawcube(a)

def drawcube(position,length):
    distance=30
    length=30
    pos=[]
    pos.append(pygame.Vector2(0,0))
    pos.append(pygame.Vector2(length,0))
    pos.append(pygame.Vector2(0,length))
    pos.append(pygame.Vector2(length,length))
    pos.append(pygame.Vector2(length*0.5,-length*0.5))
    pos.append(pygame.Vector2(length*1.5,-length*0.5))
    pos.append(pygame.Vector2(length*0.5,length*0.5))
    pos.append(pygame.Vector2(length*1.5,length*0.5))
    
    #  4--5
    # 0--1|
    # |6-|7
    # 2--3
    mid=pygame.Vector2(720,330)
    locate=pygame.Vector2(0,0)
    locate.x=position.x*length-position.z*length*0.5
    locate.y=position.y*length+position.z*length*0.5
    for i in pos:
        i+=locate+mid
    pygame.draw.polygon(screen,(70,70,70),(pos[0],pos[1],pos[3],pos[2]),5)
    pygame.draw.polygon(screen,(70,70,70),(pos[0],pos[1],pos[5],pos[4]),5)
    pygame.draw.polygon(screen,(70,70,70),(pos[4],pos[5],pos[7],pos[6]),5)
    pygame.draw.polygon(screen,(70,70,70),(pos[2],pos[3],pos[7],pos[6]),5)