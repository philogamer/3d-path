import pygame
import random
import math
pygame.init()
pygame.mixer.init()
pygame.font.init()
screen=pygame.display.set_mode((1470,690))
transparentscreen=pygame.Surface((1470,690), pygame.SRCALPHA)

class Constore:
    def __init__(self):
        self.x=10
class Mapstore:
    def __init__(self):
        self.objects=[(0,0,-2),(0,0,-1),(0,0,0),(0,0,1),(0,0,2)]