import pygame
import random
import math
import function as fun

pygame.init()
pygame.mixer.init()
pygame.font.init()
screen=pygame.display.set_mode((1470,690))
pygame.display.set_caption('survive test')
clock=pygame.time.Clock()

running=True
msto=fun.Mapstore()
csto=fun.Constore()

while running:
    dt=clock.tick(60)/1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
        keys=pygame.key.get_pressed()
    if csto.rendermap:
        fun.take_moveable(msto)
        for i in msto.objects+msto.moveable:
            a=pygame.Vector3(i)
            msto.blocks.append(fun.Path(a))
        csto.rendermap=False
    fun.move(msto,keys,dt)
    fun.drawgame(msto)
    
    
    
    
    pygame.display.update()
    
    

pygame.quit()