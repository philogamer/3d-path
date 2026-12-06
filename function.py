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
    if msto.player.move_cooldown>=0.15:
        msto.player.move_cooldown=0
        if keys[pygame.K_2]:
            if msto.player.position+pygame.Vector3(1,0,0) in msto.moveable:
                msto.player.position+=pygame.Vector3(1,0,0)
            else:
                check_position(msto)
                move_right_blocks(msto)
                
    msto.player.move_cooldown+=dt
def check_position(msto):
    go=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    for j in go:
        a=msto.player.position+pygame.Vector3(j)
        for i in msto.blocks:
            if a==i.position:
                i.is_on=pygame.Vector3(j)
                
def move_right_blocks(msto):
    for i in msto.blocks:
        if i.is_on!=pygame.Vector3(0,0,0) and i.is_on.y==0:
            a=i.position-i.is_on
            pos=i.block_able_horizontal.index(a)
            if pos==len(i.block_able_horizontal)-1:
                c=i.block_able_horizontal[0]
            else:
                c=i.block_able_horizontal[pos+1]
            if c!=i.position:
                msto.player.position=c
            else: msto.player.move_cooldown=0.15
            i.is_on=pygame.Vector3(0,0,0)
def take_moveable(msto):
    go=[(-1,0,0),(0,-1,0),(0,0,1),(1,0,0),(0,1,0),(0,0,-1)]
    for i in msto.blocks:
        for j in go:
            value=pygame.Vector3(j)
            b=pygame.Vector3(0,0,0)
            a=i.position+value
            if a not in msto.objects:
                msto.moveable.append(a)
                b+=value
            if value.y==0:
                i.block_able_horizontal.append(b+i.position)
            elif value.x==0:
                i.block_able_vertical.append(b+i.position)
            elif value.z==0:
                i.block_able_side.append(b+i.position)