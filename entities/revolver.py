
import pygame
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ASSET_FOLDER = os.path.join(BASE_DIR, "assets", "revolver")
SOUND_FOLDER = os.path.join(BASE_DIR, "sounds", "revolver")


class Revolver(object):

    def __init__(self):

        self.has_fired_since_load = False

        self.unload_chambers = []

        # Load sounds
        self.shot_sound = pygame.mixer.Sound(
            os.path.join(SOUND_FOLDER, "revolver shot 2.mp3")
        )
        self.load_sound = pygame.mixer.Sound(
            os.path.join(SOUND_FOLDER, "bullet load.mp3")
        )
        self.unload_sound = pygame.mixer.Sound(
            os.path.join(SOUND_FOLDER, "bullet drop.mp3")
        )

        # Font
        self.font = pygame.font.Font(None, 36)

        # Load magazine
        self.cylinder_image = pygame.image.load(
            os.path.join(ASSET_FOLDER, "revolver magazine.png")
        ).convert_alpha()

        self.cylinder_image = pygame.transform.scale(
            self.cylinder_image, (150, 150)
        )

        # Load bullets
        self.bullets = []

        for i in range(1, 7):
            image = pygame.image.load(
                os.path.join(ASSET_FOLDER, "bullet " + str(i) + ".PNG")
            ).convert_alpha()

            image = pygame.transform.scale(image, (150, 150))
            self.bullets.append(image)

        # Load firing pins
        self.firing_pins = []

        for i in range(1, 7):
            image = pygame.image.load(
                os.path.join(ASSET_FOLDER, "bullet firing pin " + str(i) + ".PNG")
            ).convert_alpha()

            image = image = pygame.transform.scale(image, (150, 150))
            self.firing_pins.append(image)

        # Load dented firing pins
        self.dented_pins = []

        for i in range(1, 7):
            image = pygame.image.load(
                os.path.join(ASSET_FOLDER, "dented bullet firing pin " + str(i) + ".PNG")
            ).convert_alpha()

            image = pygame.transform.scale(image, (150, 150))
            self.dented_pins.append(image)

        # Animation settings
        self.SHOT_FRAMES = 5
        self.shot_rotation_step = 60 / self.SHOT_FRAMES

        self.RELOAD_FRAMES = 15
        self.reload_rotation_step = 60 / self.RELOAD_FRAMES

        # Chamber states
        self.fired = [False] * 6
        self.loaded = [False] * 6

        self.current_chamber = 0
        self.unload_chamber = 0
        self.shots_fired = 0

        # Reload settings
        self.reloading = False
        self.reload_step = 0
        self.reload_wait = 0
        self.reload_mode = ""

        self.load_count = 0
        self.unload_count = 0

        self.RELOAD_DELAY = 20

        # Ammunition reserve
        self.bullet_count = 20

        # Animation state
        self.animating = False
        self.rotation = 0
        self.target_rotation = 0
        self.current_rotation_step = self.shot_rotation_step

    # --------------------------------------------------
    # Handle player input
    # --------------------------------------------------

    def handle_event(self, event):

        # Return True only when a real shot is fired
        shot_fired = False

        # Fire revolver
        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1 and not self.animating and not self.reloading:

                if self.shots_fired < 6:

                    # Fire current chamber
                    chamber = (self.current_chamber + 1) % 6

                    if self.loaded[chamber] and not self.fired[chamber]:

                        self.fired[chamber] = True
                        self.shot_sound.play()

                        self.shots_fired += 1
                        shot_fired = True

                    # Advance cylinder
                    self.has_fired_since_load = True
                    self.current_chamber = (self.current_chamber + 1) % 6

                    self.target_rotation += 60
                    self.current_rotation_step = self.shot_rotation_step
                    self.animating = True

        # Reload revolver
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:

                # Cancel an ongoing reload or unload
                if self.reloading:
                    self.reloading = False
                    self.reload_mode = ""
                    self.reload_step = 0
                    self.reload_wait = 0

                # Start a new reload or unload
                elif not self.animating:
                    if any(self.loaded):

                        self.unload_count = 6
                        if self.has_fired_since_load:
                            self.unload_chamber = self.current_chamber
                        else:
                            self.unload_chamber = (self.current_chamber + 1) % 6
                        self.reloading = True
                        self.reload_mode = "unload"

                    else:

                        self.load_count = min(6, self.bullet_count)

                        if self.load_count > 0:
                            self.reloading = True
                            self.reload_mode = "load"

                    self.reload_step = 0
                    self.reload_wait = 0

            # Load a chosen number of cartridges
            if event.key in (
                pygame.K_1,
                pygame.K_2,
                pygame.K_3,
                pygame.K_4,
                pygame.K_5,
                pygame.K_6
            ):

                if not self.reloading and not self.animating and not any(self.loaded):

                    requested_count = int(event.unicode)

                    self.load_count = min(requested_count, self.bullet_count)

                    if self.load_count > 0:
                        self.reloading = True
                        self.reload_mode = "load"
                        self.reload_step = 0
                        self.reload_wait = 0

        return shot_fired

    # --------------------------------------------------
    # Update animations and reload operations
    # --------------------------------------------------

    def update(self):

        # Update shooting/reload animation
        if self.animating:

            self.rotation += self.current_rotation_step

            if self.current_rotation_step > 0 and self.rotation >= self.target_rotation:
                self.rotation = self.target_rotation
                self.animating = False

            elif self.current_rotation_step < 0 and self.rotation <= self.target_rotation:
                self.rotation = self.target_rotation
                self.animating = False


        # Update reload animation
        if self.reloading and not self.animating:

            if self.reload_wait > 0:
                self.reload_wait -= 1





            elif (

                    self.reload_mode == "unload" and any(self.loaded)

            ) or (

                    self.reload_mode == "load" and self.reload_step < self.load_count

            ):

                if self.reload_mode == "unload":

                    # Select the chamber to unload
                    chamber = self.unload_chamber

                    # Remove cartridge if present
                    if self.loaded[chamber]:

                        if not self.fired[chamber]:
                            self.bullet_count += 1

                        self.loaded[chamber] = False
                        self.fired[chamber] = False
                        self.unload_sound.play()

                    # Advance unload position
                    self.unload_chamber = (self.unload_chamber - 1) % 6

                    print("Next unload chamber:", self.unload_chamber)

                elif self.reload_mode == "load":

                    # Select the chamber currently positioned
                    chamber = self.current_chamber

                    # Insert fresh cartridge
                    self.loaded[chamber] = True
                    self.fired[chamber] = False

                    self.bullet_count -= 1
                    self.load_sound.play()

                # Advance cylinder
                if self.reload_mode == "unload":

                    self.current_chamber = (self.current_chamber - 1) % 6

                    self.target_rotation -= 60
                    self.current_rotation_step = -self.reload_rotation_step

                else:
                    self.current_chamber = (self.current_chamber - 1) % 6

                    self.target_rotation -= 60
                    self.current_rotation_step = -self.reload_rotation_step

                self.animating = True

                self.reload_step += 1
                self.reload_wait = self.RELOAD_DELAY

            else:

                # Finished loading or unloading
                self.shots_fired = 0

                if self.reload_mode == "load":
                    self.has_fired_since_load = False

                self.reloading = False
                self.reload_mode = ""


    # --------------------------------------------------
    # Draw revolver
    # --------------------------------------------------

    def draw(self, screen, position):

        # Display ammunition reserve
        ammo_text = self.font.render(
            "Reserve: " + str(self.bullet_count),
            True,
            (255, 255, 255)
        )

        screen.blit(ammo_text, (20, 20))

        loaded_count = sum(self.loaded)

        loaded_text = self.font.render(
            "Loaded: " + str(loaded_count),
            True,
            (255, 255, 255)
        )

        screen.blit(loaded_text, (20, 55))

        # Assemble cylinder
        assembled_cylinder = self.cylinder_image.copy()

        # Add bullets
        for i in range(6):
            if self.loaded[i]:
                assembled_cylinder.blit(self.bullets[i], (0, 0))

        # Add firing pins
        for i in range(6):

            if self.loaded[i]:

                if self.fired[i]:
                    assembled_cylinder.blit(self.dented_pins[i], (0, 0))

                else:
                    assembled_cylinder.blit(self.firing_pins[i], (0, 0))

        # Rotate assembled cylinder
        rotated_image = pygame.transform.rotate(
            assembled_cylinder,
            self.rotation
        )

        # Keep cylinder centred at supplied position
        image_rect = rotated_image.get_rect(center=position)

        screen.blit(rotated_image, image_rect)


# ------------------------------------------------------
# Standalone revolver test
# ------------------------------------------------------

if __name__ == "__main__":

    pygame.init()
    pygame.mixer.init()

    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Revolver Simulator")

    clock = pygame.time.Clock()

    revolver = Revolver()

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            revolver.handle_event(event)

        revolver.update()

        screen.fill((30, 30, 30))

        revolver.draw(screen, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()
