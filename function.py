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
    for i in msto.blocks:
        i.draw()
    msto.player.draw()

def move(msto,keys,dt):
    if msto.player.move_cooldown>=0.1:
        msto.player.move_cooldown=0
        if keys[pygame.K_RIGHT]:
            if msto.player.position+pygame.Vector3(1,0,0) in msto.moveable:
                msto.player.position+=pygame.Vector3(1,0,0)
            else:
                check_position(msto)
                
    msto.player.move_cooldown+=dt
def check_position(msto):
    go_x=[(-1,0,0),(0,0,1),(1,0,0),(0,0,-1)]#right
    go_y=[(0,0,-1),(0,1,0),(0,0,1),(0,-1,0)]#up
    go=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    block_on=[]
    for j in go:
        a=msto.player.position+pygame.Vector3(j)
        if a in msto.objects:
            block_on.append(a)
    
        
def take_moveable(msto):
    go=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    for i in msto.objects:
        for j in go:
            a=i+pygame.Vector3(j)
            if a not in msto.objects:
                msto.moveable.append(a)
