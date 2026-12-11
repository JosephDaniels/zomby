import pygame
import sys
import random, math

# 1. Initialize Pygame
pygame.init()

# 2. Set up the display window
WORLD_WIDTH, WORLD_HEIGHT = 4000, 4000
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Zomby")

# Entity constants
BULLET_SPEED = 20

# 3. Set up colors and frame rate clock
WHITE = (255, 255, 255)
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLUE = (50, 120, 220)
YELLOW = (200, 200, 0)
clock = pygame.time.Clock()
FPS = 60

class Ball(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Bullet(object):

    def __init__(self, x, y, vx, vy):
        self.x, self.y = x,y
        self.vx, self.vy = vx, vy

    def update(self):
        self.x += self.vx
        self.y += self.vy

    def is_out_of_bounds(self):
        if self.x < 0 or self.x > WORLD_WIDTH:
            return 1
        if self.y < 0 or self.y > WORLD_HEIGHT:
            return 1
        else:
            return 0

class Player(object):
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.SCREEN_WIDTH, self.SCREEN_HEIGHT = 64, 64
        self.speed = 5
    @property
    def bottom(self):
        return self.y+self.SCREEN_HEIGHT/2

    @property
    def top(self):
        return self.y-self.SCREEN_HEIGHT/2

    @property
    def left(self):
        return self.x-self.SCREEN_WIDTH/2

    @property
    def right(self):
        return self.x+self.SCREEN_WIDTH/2

class Viewport(object):
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.SCREEN_WIDTH, self.SCREEN_HEIGHT = 768, 384
    @property
    def bottom(self):
        return self.y + self.SCREEN_HEIGHT / 2

    @property
    def top(self):
        return self.y - self.SCREEN_HEIGHT / 2

    @property
    def left(self):
        return self.x - self.SCREEN_WIDTH / 2

    @property
    def right(self):
        return self.x + self.SCREEN_WIDTH / 2
class World(object):
    def __init__(self):
        ## 1 cell is 64x64
        size = 400,400 ## Measured in cells
        self.balls = []
        self.bullets = []

    def populate_world(self):
        for n in range(20):
            x, y = random.randint(0,WORLD_WIDTH), random.randint(0,WORLD_HEIGHT);
            ball = Ball(x, y)
            self.balls.append(ball)

def test_1():
    #Main game loop
    running = True

    #Create a player rectangle (x, y, SCREEN_WIDTH, SCREEN_HEIGHT)
    player = Player(384, 192)

    world = World()
    vp = Viewport(x=player.x, y=player.y) #center viewport on player
    world.populate_world() # create a bunch of balls

    while running:
        # Handle events (e.g., closing the window)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Handle mouse
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                print ("mouse pos: %s,%s " % (mouse_pos))
                dx = mouse_pos[0]-SCREEN_WIDTH/2
                dy = mouse_pos[1]-SCREEN_HEIGHT/2
                c = math.sqrt(dx*dx+dy*dy)
                if c > 0:
                    bullet_vx = dx/c*BULLET_SPEED
                    bullet_vy = dy/c*BULLET_SPEED
                    print (bullet_vx, bullet_vy)
                    bullet = Bullet(x = player.x, y = player.y-96, vx = bullet_vx, vy = bullet_vy)
                    world.bullets.append(bullet)
                else:
                    pass

        # Check continuous key presses for smooth movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= player.speed
        if keys[pygame.K_RIGHT] and player.right < WORLD_WIDTH:
            player.x += player.speed
        if keys[pygame.K_UP] and player.top > 0:
            player.y -= player.speed
        if keys[pygame.K_DOWN] and player.bottom < WORLD_HEIGHT:
            player.y += player.speed

        # EXIT
        if keys[pygame.K_ESCAPE]:
            pygame.quit()
            sys.exit()

        # Check for mouse click events


        #Recenter viewport on player
        vp.x, vp.y = player.x, player.y

        # Fill background and draw the player
        screen.fill(WHITE)

        # Create balls
        for ball in world.balls:
            screen_x = 400+ball.x-player.x
            screen_y = 400+ball.y-player.y
            pygame.draw.circle(screen, GREEN, (screen_x, screen_y), 32)
            
        for bullet in world.bullets:
            bullet.update()
            if bullet.is_out_of_bounds():
                world.bullets.remove(bullet)
            else:
                screen_x = 400 + bullet.x - player.x
                screen_y = 400 + bullet.y - player.y
                pygame.draw.circle(screen, YELLOW, (screen_x, screen_y), 10)

        # Draw Player
        pygame.draw.rect(screen, BLUE, (400 - 32, 300 - 32, 64, 64))

        # Update the display and cap the frame rate
        pygame.display.flip()
        clock.tick(FPS)

        # print("x: %s y: %s" % (player.x, player.y))

if __name__ == "__main__":
    test_1()