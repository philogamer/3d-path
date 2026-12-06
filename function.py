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
    for i in msto.back_blocks:
        i.draw()
    msto.player.draw()
    for i in msto.front_blocks:
        i.draw()

def move(msto,keys,dt):
    if msto.player.move_cooldown>=0.1:
        msto.player.move_cooldown=0
        move_forward(msto,keys)
    if msto.player.move_cooldown>=0.1:
        msto.player.move_cooldown=0
        roll(msto,keys)
    re_order(msto)        
    msto.player.move_cooldown+=dt
def move_forward(msto,keys):
    if keys[pygame.K_RIGHT]:
        if msto.player.position+pygame.Vector3(1,0,0) in msto.moveable:
            msto.player.position+=pygame.Vector3(1,0,0)
        else:
            msto.player.move_cooldown=0.1
    elif keys[pygame.K_LEFT]:
        if msto.player.position+pygame.Vector3(-1,0,0) in msto.moveable:
            msto.player.position+=pygame.Vector3(-1,0,0)
        else:
            msto.player.move_cooldown=0.1
    elif keys[pygame.K_UP]:
        if msto.player.position+pygame.Vector3(0,-1,0) in msto.moveable:
            msto.player.position+=pygame.Vector3(0,-1,0)
        elif msto.player.position+pygame.Vector3(0,0,-1) in msto.moveable:
            msto.player.position+=pygame.Vector3(0,0,-1)
        else:
            msto.player.move_cooldown=0.1
    elif keys[pygame.K_DOWN]:
        if msto.player.position+pygame.Vector3(0,1,0) in msto.moveable:
            msto.player.position+=pygame.Vector3(0,1,0)
        elif msto.player.position+pygame.Vector3(0,0,1) in msto.moveable:
            msto.player.position+=pygame.Vector3(0,0,1)
        else:
            msto.player.move_cooldown=0.1
    else:
        msto.player.move_cooldown=0.1
def roll(msto,keys):
    if keys[pygame.K_2]:
        move_round_blocks(msto,'horizontal',1)
    elif keys[pygame.K_1]:
        move_round_blocks(msto,'horizontal',-1)
    elif keys[pygame.K_3]:
        move_round_blocks(msto,'vertical',1)
    elif keys[pygame.K_4]:
        move_round_blocks(msto,'vertical',-1)
    elif keys[pygame.K_5]:
        move_round_blocks(msto,'side',1)
    elif keys[pygame.K_6]:
        move_round_blocks(msto,'side',-1)
    else: msto.player.move_cooldown=0.1              
def move_round_blocks(msto,axis,direction):
    check_position(msto)
    for i in msto.blocks:
        if axis=='horizontal': pos_list=i.block_able_horizontal
        elif axis=='vertical': pos_list=i.block_able_vertical
        elif axis=='side': pos_list=i.block_able_side
        if (i.is_on.y==0 and axis=='horizontal') or (i.is_on.x==0 and axis=='vertical') or (i.is_on.z==0 and axis=='side'):
            if i.is_on!=pygame.Vector3(0,0,0):
                a=i.position-i.is_on
                pos=pos_list.index(a)
                if pos==len(pos_list)-1 and direction==1:
                    c=pos_list[0]
                elif pos==0 and direction==-1:
                    c=pos_list[len(pos_list)-1]
                else:
                    c=pos_list[pos+direction]
                if c!=i.position:
                    msto.player.position=c
                    break
                else: msto.player.move_cooldown=0.1
    for i in msto.blocks:
        i.is_on=pygame.Vector3(0,0,0)
            
def check_position(msto):
    go=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    for j in go:
        a=msto.player.position+pygame.Vector3(j)
        for i in msto.blocks:
            if a==i.position:
                i.is_on=pygame.Vector3(j)
            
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
            if value.x==0:
                i.block_able_vertical.append(b+i.position)
            if value.z==0:
                i.block_able_side.append(b+i.position)
                
def re_order(msto):
    msto.front_blocks=[]
    msto.back_blocks=[]
    for i in msto.blocks:
        if i.position.x>msto.player.position.x or i.position.z>msto.player.position.z or i.position.y<msto.player.position.y:
            msto.front_blocks.append(i)
        else:
            msto.back_blocks.append(i)