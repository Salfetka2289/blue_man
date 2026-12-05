import pygame
import animation
import share
import pytmx
import lvl
import Player
coins=[]
count_coins=0

class Coin():
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.picked_timer=30
        self.size=5
        self.anims={
            'idle':animation.Animation('resourspack/miscellaneous sprites/coin_anim_strip_6.png',6,self.size),
            'picked':animation.Animation('resourspack/miscellaneous sprites/coin_pickup_anim_strip_6.png',6,self.size)
        }
        self.animname='idle'
    def update(self):
        self.anims[self.animname].update()
        if self.get_coinhit().colliderect(share.player.get_hitbox()):
            self.animname='picked'
        if self.animname=='picked' and self.picked_timer>0:
            self.picked_timer-=1
            if self.picked_timer==0:
                coins.remove(self)

    def render(self,skrin):
        self.anims[self.animname].render(skrin,self.x-lvl.camerax,self.y-lvl.cameray,'right')

    def get_coinhit(self):
        return pygame.Rect([self.x,self.y],[40,40])



def load_coins():
    coins.clear()
    info=pytmx.load_pygame('tyled/безымянный.tmx')
    for i in info.get_layer_by_name('coins'):
        if i[2]!=0:
            coin=Coin(i[0]*32*2,i[1]*32*2)
            coins.append(coin)

