from pygame import *
import random

class GameSprite(sprite.Sprite):
    def __init__(self, image_, speed, rect_x, rect_y, size_x, size_y):
        super().__init__()
        self.image = transform.scale(image.load(image_), (size_x, size_y))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = rect_x
        self.rect.y = rect_y
        self.height = size_y

        if random.randint(1, 2) == 1:
            self.speed_x = speed
        else:
            self.speed_x = -speed

        if random.randint(1, 2) == 1:
            self.speed_y = speed
        else:
            self.speed_y = -speed

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

    def update_ball(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.y <= 0:
            self.rect.y = 0
            self.speed_y = -self.speed_y  
        if self.rect.y >= 600 - self.height:
            self.rect.y = 600 - self.height
            self.speed_y = -self.speed_y  



class Player(GameSprite):
    def update2(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.y < 465:  
            self.rect.y += self.speed
            
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.y < 465:
            self.rect.y += self.speed


win_width = 800
win_height = 600
window = display.set_mode((win_width, win_height))
display.set_caption("пинг-понг")

clock = time.Clock()
fps = 60


font.init()
font2 = font.SysFont("Arial", 60)
win1 = font2.render("ИГРОК 1 ПОБЕДИЛ!", True, (255, 215, 0))
win2 = font2.render("ИГРОК 2 ПОБЕДИЛ!", True, (255, 215, 0))

player1 = Player("Player1.png", 7, 2, 235, 130, 135)   
player2 = Player("Player2.png", 7, 700, 235, 130, 135)  
tennis_ball = GameSprite("tennis.png", 4, 380, 280, 40, 40)

color = (179, 0, 191)  
finish = False
game = True
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
            
    if not finish:
        window.fill(color) 
        
        player1.reset()
        player1.update()
        
        player2.reset()
        player2.update2()
        
        tennis_ball.update_ball()
        tennis_ball.reset()


        if sprite.collide_rect(player1, tennis_ball):
            tennis_ball.speed_x = tennis_ball.speed
            

        if sprite.collide_rect(player2, tennis_ball):
            tennis_ball.speed_x = -tennis_ball.speed

  
        if tennis_ball.rect.x < 0:
            finish = True
            window.blit(win2, (180, 260))
       
        if tennis_ball.rect.x > win_width:
            finish = True
            window.blit(win1, (180, 260))

    display.update()
    clock.tick(fps)
