import pygame
import sys
import random, math

# 1. Initialize Pygame
pygame.init()
pygame.mixer.init()

# 2. Set up the display window
WORLD_WIDTH, WORLD_HEIGHT = 4000, 4000
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Zomby")

# Entity constants
ZOMBIE_SIZE = 64

BULLET_SPEED = 20
BULLET_SIZE = 5

MAX_ZOMBIES = 100

# 3. Set up colors and frame rate clock
WHITE = (255, 255, 255)
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLUE = (50, 120, 220)
YELLOW = (200, 200, 0)
clock = pygame.time.Clock()
FPS = 60

class Zombie(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.speed =  100
        self.colour = GREEN

    def get_rect(self):
        return pygame.Rect(self.x - ZOMBIE_SIZE / 2, self.y - ZOMBIE_SIZE / 2, ZOMBIE_SIZE, ZOMBIE_SIZE)

    def do_damage(self):
        if self.colour == GREEN:
            self.colour = YELLOW
        elif self.colour == YELLOW:
            self.colour = RED

    def head_toward(self, x, y):
        dx = x-self.x
        dy = y-self.y
        ## Scale factor
        scale_factor = dx**2+dy**2
        if scale_factor>0:
            self.vx = self.speed*dx/scale_factor
            self.vy = self.speed*dy/scale_factor

    def update(self):
        if self.colour != RED:
            self.x+=self.vx
            self.y+=self.vy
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

    def get_rect(self):
        return pygame.Rect(self.x-BULLET_SIZE/2, self.y-BULLET_SIZE/2, BULLET_SIZE, BULLET_SIZE)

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
        self.zombies = []
        self.bullets = []

    def populate_world(self):
        for n in range(MAX_ZOMBIES):
            x, y = random.randint(0,WORLD_WIDTH), random.randint(0,WORLD_HEIGHT);
            ball = Zombie(x, y)
            self.zombies.append(ball)

def game_loop():
    #Main game loop
    running = True

    #Create a player rectangle (x, y, SCREEN_WIDTH, SCREEN_HEIGHT)
    player = Player(384, 192)

    world = World()
    vp = Viewport(x=player.x, y=player.y) #center viewport on player
    world.populate_world() # create a bunch of balls

    ## ADDING SOUNDS
    pew = pygame.mixer.Sound("sounds/Pew Alan Sound FX.mp3")
    zombie_ack = pygame.mixer.Sound("sounds/zombie ack.mp3")
    zombie_oof = pygame.mixer.Sound("sounds/zombie oof.mp3")
    zombie_ugh = pygame.mixer.Sound("sounds/zombie ugh.mp3")
    zombie_sounds = [zombie_ack,zombie_ugh,zombie_oof]


    while running:
        # 1) Handle events (e.g., closing the window)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Handle mouse
            if event.type == pygame.MOUSEBUTTONDOWN:
                pew.play()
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
        if keys[pygame.K_a] and player.left > 0:
            player.x -= player.speed
        if keys[pygame.K_d] and player.right < WORLD_WIDTH:
            player.x += player.speed
        if keys[pygame.K_w] and player.top > 0:
            player.y -= player.speed
        if keys[pygame.K_s] and player.bottom < WORLD_HEIGHT:
            player.y += player.speed

        # EXIT
        if keys[pygame.K_ESCAPE]:
            pygame.quit()
            sys.exit()

        # Check for mouse click events

         # 2) Update all the zombies'
        for z in world.zombies:
            z.head_toward(player.x,player.y)
            z.update()
        #Recenter viewport on player
        vp.x, vp.y = player.x, player.y

        # Fill background and draw the player
        screen.fill(WHITE)

        # Create zombie
        for z in world.zombies:
            screen_x = 400+z.x-player.x
            screen_y = 400+z.y-player.y
            pygame.draw.circle(screen, z.colour, (screen_x, screen_y), ZOMBIE_SIZE / 2)
            
        for bullet in world.bullets:
            bullet.update()
            if bullet.is_out_of_bounds():
                world.bullets.remove(bullet)
            else:
                screen_x = 400 + bullet.x - player.x
                screen_y = 400 + bullet.y - player.y
                pygame.draw.circle(screen, YELLOW, (screen_x, screen_y), BULLET_SIZE)

        # Draw Player
        pygame.draw.rect(screen, BLUE, (400 - 32, 300 - 32, 64, 64))

        ## Test Collisions

        ## Test if zombies are touching any bullets

        for z in world.zombies:
            collide = z.get_rect().collidelist([bullet.get_rect() for bullet in world.bullets])
            if collide>-1:
                if z.colour == GREEN:
                    random.choice([zombie_oof,zombie_ack]).play()
                elif z.colour == YELLOW:
                    zombie_ugh.play()

                z.do_damage()
                del world.bullets[collide]

        ## Test if player is touching any zombies

        # Update the display and cap the frame rate
        pygame.display.flip()
        clock.tick(FPS)

        # print("x: %s y: %s" % (player.x, player.y))

if __name__ == "__main__":
    game_loop()