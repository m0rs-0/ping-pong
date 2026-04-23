from pygame import *
from random import randint, random

life = 3
lost = 0
score = 0

class GameSprite(sprite.Sprite):
    def __init__(self, sprite_image, x, y, size_x, size_y, speed):
        super().__init__()
        self.image = transform.scale(image.load(sprite_image), (size_x, size_y))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update_right(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.y < 400:
            self.rect.y += self.speed
    
    def update_left(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.y < 400:
            self.rect.y += self.speed


window = display.set_mode((600, 500))
display.set_caption('Ping Ponng')
back = (200,255,255)
window.fill(back)


# шрифт
font.init()
font1 = font.Font(None, 70)
win_1 = font1.render('ПОБЕДА 1', True, (255,0,0))
win_2 = font1.render('ПОБЕДА 2', True, (0,0,255))


# Создание объектов
player1 = Player('racket1.png', 30, 200, 50, 150, 5)
player2 = Player('racket1.png', 520, 200, 50, 150, 5)
ball=GameSprite('tennis-ball.png', 200, 200, 50, 50, 5)


game = True
finish = False
clock = time.Clock()

speed_x, speed_y =3,3


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False


    if finish != True:
        window.fill(back)
        player1.update_left()
        player2.update_right()

        ball.rect.x += speed_x
        ball.rect.y += speed_y

        if sprite.collide_rect(player1, ball) or sprite.collide_rect(player2, ball):
            speed_x *= -1


        if ball.rect.y < 0 or ball.rect.y > 450:
            speed_y *= -1

        if ball.rect.x <0:
            finish = True
            window.blit(win_1, (200,200))
            #game=False   


        if ball.rect.y <0:
            finish = True
            window.blit(win_2, (200,200))
            #game=False   

        player1.reset()
        player2.reset()
        ball.reset()

        # Проигрыш
        if life <= 0 or lost >= 3:
            finish = True
            window.blit(lose, (200, 200))
        
        # Выигрыш
        if score >= 100:
            finish = True
            window.blit(win, (200, 200))


        display.update()
    clock.tick(60)