import pygame
import os
import random

pygame.init()
SIZE = WIDTH, HEIGHT = 900, 500
WIN = pygame.display.set_mode(SIZE)
pygame.display.set_caption("Pong")
FPS = 165
BORDER = pygame.image.load(os.path.join("sprites", "border.png"))

PLAYER_X, PLAYER_Y = 20, 250
PLAYER2_X, PLAYER2_Y = 875, 250

FINAL_SPRITE_SIZE = FINAL_SPRITE_WIDTH, FINAL_SPRITE_HEIGHT = 200, 300
FINAL_SPRITE = pygame.image.load(os.path.join("sprites", "10.png"))
# 100px/second
BAR_VELOCITY = 300
BALL = pygame.image.load(os.path.join("sprites", "BALL.png"))
BALL_X, BALL_Y = pygame.math.Vector2(430,0)

BAT = pygame.image.load(os.path.join("sprites", "BAT 2.png"))
BAT2 = pygame.image.load(os.path.join("sprites", "BAT 2.png"))

BORDER_X, BORDER_Y = 450, 0
    
PLAYER1_SCORE = 0
PLAYER2_SCORE = 0
FONT = pygame.font.SysFont('raleway', 24)
TEXT = FONT.render('Press Space to Retry', True, (255, 255, 255))


class MainLoop:
    def __init__(self):
        # initializing variables
        
        self.ball_velocity = pygame.math.Vector2(200,150)
        self.score_sprite = pygame.image.load(os.path.join("sprites", f"{str(PLAYER1_SCORE)}.png"))
        self.score2_sprite = pygame.image.load(os.path.join("sprites", f"{str(PLAYER2_SCORE)}.png"))
        self.clock = pygame.time.Clock()
        self.pos_player1 = pygame.math.Vector2(20,250)
        self.pos_player2 = pygame.math.Vector2(875,250)
        self.rect_player1 = pygame.Rect(self.pos_player1.x, self.pos_player1.y, 16, 64)
        self.rect_player2 = pygame.Rect(self.pos_player2.x, self.pos_player2.y, 16, 64)
        self.pos_ball = pygame.math.Vector2(430,0)
        self.rect_ball = pygame.Rect(self.pos_ball.x, self.pos_ball.y, 30, 25)
        self.ball_collision_timer = 300
        self.last_collision_ball = 0
        self.border = pygame.Rect(BORDER_X, BORDER_Y, 30, HEIGHT)
        self.pause = False
        self.run = True
        self.retry = False
        # Main Game Loop
        while self.run:
            self.keys_pressed = pygame.key.get_pressed()
            # Checks for close button and Pause Button.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.pause = not self.pause
                        if not self.pause:
                            self.clock.tick(0)
                    elif event.key == pygame.K_SPACE:
                        self.retry = True
                        self.run = False
            
            if self.pause:
                continue
            dt = self.clock.tick(FPS) / 1000.0
            self.draw()
            self.player_movement(dt)
            self.ball_movement(dt)
        pygame.quit()
        quit()

    def player_movement(self, dt):
        # Movement Keys for the player
        if self.keys_pressed[pygame.K_s]:
            self.pos_player1.y += BAR_VELOCITY * dt
            self.rect_player1.top = self.pos_player1.y
        elif self.keys_pressed[pygame.K_w]:
            self.pos_player1.y -= BAR_VELOCITY * dt
            self.rect_player1.top = self.pos_player1.y
        elif self.keys_pressed[pygame.K_DOWN]:
            self.pos_player2.y += BAR_VELOCITY * dt
            self.rect_player2.top = self.pos_player2.y
        elif self.keys_pressed[pygame.K_UP]:
            self.pos_player2.y -= BAR_VELOCITY * dt
            self.rect_player2.top = self.pos_player2.y

    def draw(self):
        WIN.fill((0, 0, 0))
        # Checks for Score, if 10, uses a special sprite and ends game
        if PLAYER1_SCORE == 10 or PLAYER2_SCORE == 10:
            final_sprite = pygame.transform.scale(FINAL_SPRITE, (300, 300))
            WIN.blit(final_sprite, (300, 60))
            self.pause = True
        else:
            pygame.draw.rect(WIN,(255,255,255),(BORDER_X,BORDER_Y,30,500))
            WIN.blit(self.score_sprite, (400, 10))
            WIN.blit(self.score2_sprite, (500, 10))
            WIN.blit(BALL, self.rect_ball)
            WIN.blit(BAT, self.rect_player1)
            WIN.blit(BAT2, self.rect_player2)
        pygame.display.update()

    def ball_movement(self, dt):
        if self.pause: return
        global PLAYER1_SCORE, PLAYER2_SCORE
        self.pos_ball += self.ball_velocity * dt
        self.rect_ball.topleft = (int(self.pos_ball.x), int(self.pos_ball.y))
        current_time = pygame.time.get_ticks()
        # Ball-Screen-Border Collision, Increases Score for left and right side collision
        if self.rect_ball.right >= WIDTH:
            PLAYER1_SCORE += 1
            MainLoop()
        elif self.rect_ball.left <= 0:
            PLAYER2_SCORE += 1
            MainLoop()
        # Reverses Direction for Top and Bottom collision
        elif self.rect_ball.bottom >= HEIGHT or self.rect_ball.top <= 0:
            self.ball_velocity.y *= -1
        # To prevent multiple collisions in succession
        if current_time - self.last_collision_ball > self.ball_collision_timer:
            if self.rect_ball.colliderect(self.rect_player1) or self.rect_ball.colliderect(self.rect_player2):
                self.ball_velocity.x *= -1
                speed_boost = random.uniform(1.05,1.15)
                self.ball_velocity = self.ball_velocity.normalize() * (self.ball_velocity.length() * speed_boost)
        

# Meant to be a script, Don't import it
if __name__ == '__main__':
    MainLoop()
