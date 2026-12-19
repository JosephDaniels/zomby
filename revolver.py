
import pygame
import sys

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Load sounds
shot_sound = pygame.mixer.Sound("sounds/revolver shot 2.mp3")
load_sound = pygame.mixer.Sound("sounds/bullet load.mp3")
unload_sound = pygame.mixer.Sound("sounds/bullet drop.mp3")

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Font settings
font = pygame.font.Font(None, 36)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Revolver Simulator")

clock = pygame.time.Clock()

# Asset folder
ASSET_FOLDER = "assets/revolver/"

# Load magazine
cylinder_image = pygame.image.load(
    ASSET_FOLDER + "revolver magazine.png"
).convert_alpha()

cylinder_image = pygame.transform.scale(cylinder_image, (300, 300))

# Load bullets
bullets = []

bullet_count = 20

for i in range(1, 7):
    image = pygame.image.load(
        ASSET_FOLDER + "bullet " + str(i) + ".PNG"
    ).convert_alpha()

    image = pygame.transform.scale(image, (300, 300))
    bullets.append(image)

# Rotation settings
rotation = 0
target_rotation = 0

# Load firing pins
firing_pins = []

for i in range(1, 7):
    image = pygame.image.load(
        ASSET_FOLDER + "bullet firing pin " + str(i) + ".PNG"
    ).convert_alpha()

    image = pygame.transform.scale(image, (300, 300))
    firing_pins.append(image)

# Load dented firing pins
dented_pins = []

for i in range(1, 7):
    image = pygame.image.load(
        ASSET_FOLDER + "dented bullet firing pin " + str(i) + ".PNG"
    ).convert_alpha()

    image = pygame.transform.scale(image, (300, 300))
    dented_pins.append(image)

# Shooting animation
SHOT_FRAMES = 5
shot_rotation_step = 60 / SHOT_FRAMES

# Reload animation
RELOAD_FRAMES = 15
reload_rotation_step = 60 / RELOAD_FRAMES

# Chamber states
fired = [False, False, False, False, False, False]

# Current chamber
current_chamber = 0

# Reload settings
shots_fired = 0
reloading = False
reload_step = 0
reload_wait = 0
reload_mode = ""
load_start_chamber = 0

load_count = 0
unload_count = 0

RELOAD_DELAY = 20

# Cartridge states
loaded = [True, True, True, True, True, True]

# Ammunition reserve
bullet_count = 20

# Animation state
animating = False
current_rotation_step = shot_rotation_step

# Main loop
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Fire revolver
        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1 and not animating and not reloading:

                if shots_fired < 6:
                    # Fire current chamber
                    chamber = (current_chamber + 1) % 6

                    if loaded[chamber] and not fired[chamber]:
                        fired[chamber] = True
                        shot_sound.play()

                        shots_fired += 1

                    # Advance cylinder
                    current_chamber = (current_chamber + 1) % 6

                    target_rotation += 60
                    current_rotation_step = shot_rotation_step
                    animating = True

        # Reload revolver
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:

                if not reloading and not animating:

                    if any(loaded):
                        # Unload existing cartridges
                        unload_count = sum(loaded)
                        reloading = True
                        reload_mode = "unload"


                    else:

                        # Load from ammunition reserve

                        load_count = min(6, bullet_count)

                        if load_count > 0:
                            reloading = True

                            reload_mode = "load"

                    reload_step = 0
                    reload_wait = 0

            # Load a chosen number of cartridges
            if event.key in (
                    pygame.K_1,
                    pygame.K_2,
                    pygame.K_3,
                    pygame.K_4,
                    pygame.K_5,
                    pygame.K_6
            ):

                if not reloading and not animating and not any(loaded):
                    load_count = int(event.unicode)

                    reloading = True
                    reload_mode = "load"
                    reload_step = 0
                    reload_wait = 0

                    load_start_chamber = current_chamber

    # Update animation
    if animating:

        rotation += current_rotation_step

        if current_rotation_step > 0 and rotation >= target_rotation:
            rotation = target_rotation
            animating = False

        elif current_rotation_step < 0 and rotation <= target_rotation:
            rotation = target_rotation
            animating = False

    # Update reload animation
    if reloading and not animating:

        if reload_wait > 0:
            reload_wait -= 1


        elif reload_step < (unload_count if reload_mode == "unload" else load_count):

            # Select the chamber currently positioned
            chamber = current_chamber

            if reload_mode == "unload":

                # Remove cartridge if one is present
                if loaded[chamber]:
                    loaded[chamber] = False
                    fired[chamber] = False
                    unload_sound.play()


            elif reload_mode == "load":

                # Insert fresh cartridge

                loaded[chamber] = True

                fired[chamber] = False

                bullet_count -= 1

                load_sound.play()

            # Advance cylinder
            current_chamber = (current_chamber - 1) % 6

            target_rotation -= 60
            current_rotation_step = -reload_rotation_step

            animating = True

            reload_step += 1
            reload_wait = RELOAD_DELAY

        else:

            # Finished loading or unloading
            shots_fired = 0
            reloading = False
            reload_mode = ""

    # Draw everything
    screen.fill((30, 30, 30))

    # Display ammunition reserve
    ammo_text = font.render(
        "Reserve: " + str(bullet_count),
        True,
        (255, 255, 255)
    )

    screen.blit(ammo_text, (20, 20))

    # Assemble cylinder
    assembled_cylinder = cylinder_image.copy()

    # Add bullets
    for i in range(6):

        if loaded[i]:
            assembled_cylinder.blit(bullets[i], (0, 0))

    # TEST: Do not draw any bullets

    # Add firing pins
    for i in range(6):

        if loaded[i]:

            if fired[i]:
                assembled_cylinder.blit(dented_pins[i], (0, 0))

            else:
                assembled_cylinder.blit(firing_pins[i], (0, 0))

    # Rotate assembled cylinder
    rotated_image = pygame.transform.rotate(
        assembled_cylinder,
        rotation
    )

    # Keep cylinder centred
    image_rect = rotated_image.get_rect(
        center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    )

    screen.blit(rotated_image, image_rect)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
sys.exit()
