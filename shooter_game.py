 
from pygame import *
from random import randint
from time import sleep
window = display.set_mode((700, 500))
display.set_caption('Mukbang')
fps = time.Clock()
bg = transform.scale(image.load('mcd.jpg'), (700, 500))

#mixer.init()
#mixer.music.load("space.ogg")
#mixer.music.play()
#   fire_sound = mixer.Sound('fire.ogg')

class GameSprite(sprite.Sprite):
    def __init__ (self,img,x,y,w,h,speed):
        super().__init__()
        self.image = transform.scale(image.load(img),(w,h))
        self.x = x
        self.y = y
        self.speed = speed                    
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
            window.blit(self.image, (self.rect.x, self.rect.y))            
bullets = sprite.Group()

class Player(GameSprite):
    def update(self):
        key_pressed = key.get_pressed()
        if key_pressed[K_RIGHT] and self.rect.x < (700-75):
               self.rect.x += self.speed
        if key_pressed[K_LEFT] and self.rect.x > 5 :
             self.rect.x -= self.speed
#    def fire(self):
#        b = Bullet("burgers.png",self.rect.x,self.rect.y,5, 10, randint(1,10))
#        bullets.add(b)




class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global miss
        if self.rect.y >= 500:
            self.rect.x = randint(65,700-65)
            self.rect.y = 0

#class Bullet(GameSprite):
#    def update(self):
#        self.rect.y -= self.speed
#        if self.rect.y <= 0:
#           self.kill()



miss = 0
score = 0
enemys = sprite.Group()
for e in range(1,5):
    enemy = Enemy('burgers.png',randint(65,700),0,67,67,0.6)
    enemys.add(enemy)


p1 = Player('caseoh.png',320,387,120,120,3)


font.init()
font1 = font.Font(None, 36)
font2 = font.Font(None, 74)
game = True
gameover = False
while game is True:
    for e in event.get():
        if e.type == QUIT:
            game = False
        
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                p1.fire()

    if gameover != True:
        window.blit(bg,(0,0))
        fps.tick(180)
        p1.reset()
        p1.update()

        #bullets.draw(window)
        #bullets.update(
        text_score = font1.render('Score :'+str(score),1,(255,255,255))
        window.blit(text_score,(50,50))
        enemys.draw(window)
        enemys.update()
        display.update()

    if score > 30:
        text_win = font2.render("YOU WIN!" ,1,(255,255,255))
        window.blit(text_win,(200,350))
        display.update()
        sleep(30)
        game = False

    collides = sprite.spritecollide(p1, enemys,True)
    for c in collides:
        score += 1
        enemy = Enemy('burgers.png',randint(65,700),0,67,67,0.6)
        enemys.add(enemy)

          