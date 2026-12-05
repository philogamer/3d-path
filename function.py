import pygame
import random
import math
from information import *
pygame.init()
pygame.mixer.init()
pygame.font.init()

def write(text,font,color,position,screen):
    screen.blit(font.render(text,True,color),position)

def drawcube(position):
    length=70
    pos=[]
    pos.append(pygame.Vector2(0,0))
    pos.append(pygame.Vector2(0,length))
    pos.append(pygame.Vector2(length,0))
    pos.append(pygame.Vector2(length,length))
    pos.append(pygame.Vector2(length*0.5,-length*0.5))
    pos.append(pygame.Vector2(length*1.5,-length*0.5))
    pos.append(pygame.Vector2(length*1.5,length*0.5))
    
    #  4--5
    # 0--1|
    # |  |6
    # 2--3
    mid=pygame.Vector2(700,350)
    locate=pygame.Vector2(0,0)
    locate.x=position.x*length+position.z*length*0.5
    locate.y=position.y*length+position.z*length*0.5
    for i in pos:
        i+=locate+mid
    print(pos)