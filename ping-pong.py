from pygame import *
import random
class GameSprite(sprite.Sprite):
    def __init__(self, image_, speed, rect_y, rect_x, size_x, size_y):
        super().__init__()
        self.image = transform.scale(image.load(image_),(size_x, size_y))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.y = rect_y
        self.rect.x = rect_x
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
    def polya(self):
        if self.rect.y == 2 or self.rect.y == 498:
            self.rect.y -= self.speed 

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        global score
        if self.rect.y > win_up:
            self.rect.y = 0
            self.rect.x = random.randint(80, win_up - 80)



class Player(GameSprite):
    def update2(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.y > 2:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.y < 475:
            self.rect.y += self.speed
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.y < 475:
            self.rect.y += self.speed

win_width = 700
win_up = 500
window = display.set_mode((win_width , win_up))
display.set_caption("пинг-понг")
#background = transform.scale(fill("red")),(700 , 500)

clock = time.Clock()
fps = 60
'''
mixer.init()
mixer.music.load("space.ogg")
mixer.music.play(-1)
bullet_sound = mixer.Sound("fire.ogg")
'''

font.init()
font1 = font.SysFont('Artial', 36)
font2 = font.SysFont("Artial", 100)
win = font2.render("YOU WIN!", True, (255, 215, 0))
lose = font2.render("YOU LOSE!", True, (255, 0, 0))
player1 = Player("Player1.png", 5, 250, 2, 165, 130)
player2 = Player("Player2.png", 5, 250, 665, 165, 130)
tennis_ball = GameSprite("tennis.png", 2, 250, 350, 75, 75)
window = display.set_mode((800, 600))

color = (179, 0, 191)
game = True
finish = False
x_or_y = random.randint(1,2)
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if finish != True:
        #window.blit(background, (0, 0))
        window.fill(color) 
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        tennis_ball.reset()
        tennis_ball.polya()
    if x_or_y == 1:
        tennis_ball.rect.y -= tennis_ball.speed
        tennis_ball.rect.x -= tennis_ball.speed
    if x_or_y == 2:
        tennis_ball.rect.y += tennis_ball.speed
        tennis_ball.rect.x += tennis_ball.speed

    if sprite.collide_rect(player1, tennis_ball):
        tennis_ball.speed = -2
    
    if sprite.collide_rect(player2, tennis_ball):
        tennis_ball.speed = 2

    
    display.update()
    clock.tick(fps)