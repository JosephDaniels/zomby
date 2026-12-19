import pygame
import sys
import random, math

from data.character_storage import load_character, get_saved_characters

from data.settings import SCREEN_WIDTH, SCREEN_HEIGHT, WORLD_WIDTH, WORLD_HEIGHT, DEFAULT_ZOMBIE_SIZE

from data.constant import GREEN, YELLOW, BLUE, WHITE


# Loading stuff into game...
from entities.revolver import Revolver ## Bang bang!!!

from entities.zombie import Zombie
from entities.bullet import Bullet

from data.human_generator import generate_random_human

# 1. Initialize Pygame
pygame.init()
pygame.mixer.init()

# 2. Set up the display window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Zomby")

# Entity constants

BULLET_SPEED = 20
BULLET_SIZE = 5

MAX_ZOMBIES = 100

# Set Up

ammo_font = pygame.font.Font(None, 36)

# 3. Set up colors and frame rate clock

clock = pygame.time.Clock()
FPS = 60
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
            z = Zombie(x, y, size =DEFAULT_ZOMBIE_SIZE)
            self.zombies.append(z)

def title_screen():
    font = pygame.font.Font(None, 80)

    buttons = [
        Button(300, 250, 200, 50, "New Game"),
        Button(300, 320, 200, 50, "Load Character"),
        Button(300, 390, 200, 50, "Quit")
    ]

    while True:
        screen.fill((20, 20, 20))

        title = font.render("ZOMBY", True, GREEN)
        title_rect = title.get_rect(center=(400, 120))
        screen.blit(title, title_rect)

        for button in buttons:
            button.draw(screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                for button in buttons:
                    if button.clicked(event.pos):
                        if button.text == "New Game":
                            return "new_game"

                        elif button.text == "Load Character":
                            return "load_character"

                        elif button.text == "Quit":
                            pygame.quit()
                            sys.exit()

        pygame.display.flip()
        clock.tick(FPS)

def pause_screen():
    font = pygame.font.Font(None, 80)

    buttons = [
        Button(300, 200, 200, 50, "Resume"),
        Button(300, 270, 200, 50, "Main Menu"),
        Button(300, 340, 200, 50, "Settings"),
        Button(300, 410, 200, 50, "Quit")
    ]

    while True:
        screen.fill((20, 20, 20))

        title = font.render("PAUSED", True, YELLOW)
        screen.blit(title, title.get_rect(center=(400, 110)))

        for button in buttons:
            button.draw(screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "resume"

            if event.type == pygame.MOUSEBUTTONDOWN:
                for button in buttons:
                    if button.clicked(event.pos):

                        if button.text == "Resume":
                            return "resume"

                        elif button.text == "Main Menu":
                            return "main_menu"

                        elif button.text == "Settings":
                            print("Settings coming soon!")

                        elif button.text == "Quit":
                            pygame.quit()
                            sys.exit()

        pygame.display.flip()
        clock.tick(FPS)
class Button(object):
    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text

    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            colour = (150, 150, 150)
        else:
            colour = (80, 80, 80)

        pygame.draw.rect(screen, colour, self.rect)

        font = pygame.font.Font(None, 36)
        text_surface = font.render(self.text, True, WHITE)

        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def clicked(self, pos):
        return self.rect.collidepoint(pos)

def character_select_screen():
    characters = get_saved_characters()

    if not characters:
        print("No saved characters found!")
        return None

    buttons = []

    for i, filename in enumerate(characters):
        button = Button(250, 150 + i * 60, 300, 45, filename[:-5])
        buttons.append((button, filename))

    while True:
        screen.fill((20, 20, 20))

        font = pygame.font.Font(None, 60)
        title = font.render("Select Character", True, GREEN)
        screen.blit(title, title.get_rect(center=(400, 70)))

        for button, filename in buttons:
            button.draw(screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                for button, filename in buttons:
                    if button.clicked(event.pos):
                        return load_character(filename)

        pygame.display.flip()
        clock.tick(FPS)
def game_loop():
    human = None

    choice = title_screen()

    if choice == "new_game":
        human = generate_random_human()

    elif choice == "load_character":
        human = character_select_screen()

    if human is None:
        return

    #Main game loop
    running = True

    #Create a player rectangle (x, y, SCREEN_WIDTH, SCREEN_HEIGHT)
    player = Player(384, 192)

    #Give us a gun
    revolver = Revolver()

    #Create the world
    world = World()
    vp = Viewport(x=player.x, y=player.y) #center viewport on player
    world.populate_world() # create a bunch of zombies

    ## ADDING SOUNDS
    # pew = pygame.mixer.Sound("sounds/Pew Alan Sound FX.mp3")
    zombie_ack = pygame.mixer.Sound("sounds/zombie ack.mp3")
    zombie_oof = pygame.mixer.Sound("sounds/zombie oof.mp3")
    zombie_ugh = pygame.mixer.Sound("sounds/zombie ugh.mp3")
    zombie_sounds = [zombie_ack,zombie_ugh,zombie_oof]


    while running:
        # 1) Handle events (e.g., closing the window)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Pause
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    action = pause_screen()

                    if action == "main_menu":
                        return


            # Pass every event to the revolver
            shot_fired = revolver.handle_event(event)
            if shot_fired:
                mouse_pos = event.pos

                dx = mouse_pos[0] - SCREEN_WIDTH / 2
                dy = mouse_pos[1] - SCREEN_HEIGHT / 2

                distance = math.sqrt(dx * dx + dy * dy)

                if distance > 0:
                    bullet_vx = dx / distance * BULLET_SPEED
                    bullet_vy = dy / distance * BULLET_SPEED

                    bullet = Bullet(
                        x=player.x,
                        y=player.y,
                        vx=bullet_vx,
                        vy=bullet_vy
                    )

                    world.bullets.append(bullet)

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

        # Check for mouse click events

        # Update Revolver
        revolver.update()

         # Update all the zombies
        for z in world.zombies:
            z.head_toward(player.x,player.y)
            z.update()

        #Recenter viewport on player
        vp.x, vp.y = player.x, player.y

        # Fill background and draw the player
        screen.fill(WHITE)

        # Create zombie
        for z in world.zombies:
            screen_x = 400 + z.x - player.x
            screen_y = 300 + z.y - player.y
            pygame.draw.circle(screen, z.colour, (screen_x, screen_y), DEFAULT_ZOMBIE_SIZE / 2)

        for bullet in world.bullets:
            bullet.update()
            if bullet.is_out_of_bounds():
                world.bullets.remove(bullet)
            else:
                screen_x = 400 + bullet.x - player.x
                screen_y = 300 + bullet.y - player.y
                pygame.draw.circle(screen, YELLOW, (screen_x, screen_y), BULLET_SIZE)

        # Draw Player
        pygame.draw.rect(screen, BLUE, (400 - 32, 300 - 32, 64, 64))

        # Draw revolver in bottom-right corner
        revolver.draw(screen, (SCREEN_WIDTH - 75, SCREEN_HEIGHT - 75))

        # Display ammunition reserve above revolver
        ammo_text = ammo_font.render(
            "Ammo: " + str(revolver.bullet_count),
            True,
            (0, 0, 0)
        )

        ammo_rect = ammo_text.get_rect(
            midbottom=(SCREEN_WIDTH - 75, SCREEN_HEIGHT - 165)
        )

        screen.blit(ammo_text, ammo_rect)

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
    while True:
        game_loop()