import pygame
import random
import math
from information import *
pygame.init()
pygame.mixer.init()
pygame.font.init()

def write(text,font,color,position,screen):
    screen.blit(font.render(text,True,color),position)

def re_order(msto):
    msto.front_blocks=[]
    msto.back_blocks=[]
    a=-1
    for i in msto.blocks:
        if (i.position.z,i.position.y,i.position.x)>(msto.player.position.z,msto.player.position.y,msto.player.position.x):
            a=msto.blocks.index(i)
            break
    if a!=-1:
        msto.back_blocks=msto.blocks[:a]
        msto.front_blocks=msto.blocks[a:]
    else:
        msto.back_blocks=msto.blocks.copy()
def drawgame(msto):
    screen.fill((0,0,0))
    for i in msto.back_blocks:
        i.draw()
    msto.player.draw()
    for i in msto.front_blocks:
        i.draw()

def random_map(msto,csto):
    if csto.rendermap:
        start=(random.randint(-8,8),random.randint(-5,5),random.randint(-4,4))
        msto.objects.append(pygame.Vector3(start))
        prestart=[]
        while True:
            go=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
            while True:
                if len(msto.objects)>100:break
                if len(go)!=0: move=random.choice(go)
                else: break
                position_vector=pygame.Vector3(start)+pygame.Vector3(move)
                if (position_vector not in msto.objects) and (position_vector).x<20 and (position_vector).x>-20 and (position_vector).y>-5 and (position_vector).y<5 and (position_vector).z<4 and (position_vector).z>-4:
                    loot=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),(0,0,0)]
                    pre_check=[]
                    for i in loot:
                        for j in loot:
                            pre_check.append(tuple(pygame.Vector3(i)+pygame.Vector3(j)))
                    check=set(pre_check)
                    a=0
                    for i in check:
                        if position_vector+pygame.Vector3(i) in msto.objects:
                            a+=1
                    if a>2:
                        go.remove(move)
                    else:
                        start=pygame.Vector3(position_vector)
                        msto.objects.append(start)
                        go=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
                else:
                    go.remove(move)
            have_go_able=False
            go=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
            if len(msto.objects)<100:
                for i in [x for x in msto.objects if x not in prestart]:
                    a=0
                    for j in go:
                        if (i+pygame.Vector3(j)) not in msto.objects:
                            a+=1
                    if a>=3:
                        start=pygame.Vector3(i)
                        prestart.append(start)
                        have_go_able=True
                        break
            else:
                break
            if not have_go_able: 
                break
        arrange_blocks(msto)
        for i in msto.objects:
            msto.blocks.append(Path(i))
        take_moveable(msto)   
        csto.rendermap=False
        #msto.player.position=random.choice(msto.objects)
def arrange_blocks(msto):
    check=msto.objects.copy()
    large=msto.objects.copy()
    msto.objects=[]
    min_z=100
    max_z=-100
    for i in large:
        if i.z<min_z: min_z=i.z
        if i.z>max_z: max_z=i.z
    for j in range(int(min_z),int(max_z+1)):
        a=[x for x in check if x.z==j]
        min_y=100
        max_y=-100
        for i in a:
            if i.y<min_y: min_y=i.y
            if i.y>max_y: max_y=i.y
        if a:
            for k in range(int(min_y),int(max_y+1)):
                b=[x for x in a if x.y==k]
                min_x=100
                max_x=-100
                for i in b:
                    if i.x<min_x: min_x=i.x
                    if i.x>max_x: max_x=i.x
                if b:
                    for l in range(int(min_x),int(max_x+1)):
                        for j in b:
                            if int(j.x)==l:
                                msto.objects.append(j)
                                
def take_moveable(msto):
    msto.moveable=[]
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
def move(msto,keys,dt):
    if keys[pygame.K_1]:
        msto.move_style=1
    if keys[pygame.K_2]:
        msto.move_style=2
    if keys[pygame.K_3]:
        msto.move_style=3
    if msto.player.move_cooldown>=0.1:
        msto.player.move_cooldown=0
        if msto.move_style==1:
            move_forward(msto,keys)
        elif msto.move_style==2:
            move_and_roll(msto,keys)
        elif msto.move_style==3:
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
        if msto.player.position+pygame.Vector3(0,1,0) in msto.moveable:
            msto.player.position+=pygame.Vector3(0,1,0)
        else:
            msto.player.move_cooldown=0.1
    elif keys[pygame.K_DOWN]:
        if msto.player.position+pygame.Vector3(0,-1,0) in msto.moveable:
            msto.player.position+=pygame.Vector3(0,-1,0)
        else:
            msto.player.move_cooldown=0.1
    else:
        msto.player.move_cooldown=0.1
def move_and_roll(msto,keys):
    if keys[pygame.K_UP]:
        if msto.player.position+pygame.Vector3(0,0,-1) in msto.moveable:
            msto.player.position+=pygame.Vector3(0,0,-1)
        else:
            msto.player.move_cooldown=0.1
    elif keys[pygame.K_DOWN]:
        if msto.player.position+pygame.Vector3(0,0,1) in msto.moveable:
            msto.player.position+=pygame.Vector3(0,0,1)
        else:
            msto.player.move_cooldown=0.1
    elif keys[pygame.K_LEFT]:
        move_round_blocks(msto,'side',1)
    elif keys[pygame.K_RIGHT]:
        move_round_blocks(msto,'side',-1)
    else:
        msto.player.move_cooldown=0.1
def roll(msto,keys):
    if keys[pygame.K_RIGHT]:
        move_round_blocks(msto,'horizontal',1)
    elif keys[pygame.K_LEFT]:
        move_round_blocks(msto,'horizontal',-1)
    elif keys[pygame.K_UP]:
        move_round_blocks(msto,'vertical',1)
    elif keys[pygame.K_DOWN]:
        move_round_blocks(msto,'vertical',-1)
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
                if a in pos_list:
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

def check_axis_roll(msto,old_position,position):
    same=[]
    old_pos_list=cube_position(old_position)
    pos_list=cube_position(position)
    if old_pos_list!=pos_list:
        same=list(set(old_pos_list).intersection(pos_list))
    return same
def cube_position(position):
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
    return pos



