import pygame

# Inventory settings
GRID_WIDTH = 10
GRID_HEIGHT = 6
CELL_SIZE = 48

class Item(object):
    def __init__(self, name, shape, colour):
        self.name = name
        self.shape = shape
        self.colour = colour

    def rotate(self):
        height = max(y for x, y in self.shape) + 1

        rotated = []

        for x, y in self.shape:
            rotated.append((height - 1 - y, x))

        self.shape = rotated

    def get_width(self):
        return max(x for x, y in self.shape) + 1

    def get_height(self):
        return max(y for x, y in self.shape) + 1

pistol = Item("Pistol", [
    (0, 0),
    (1, 0),
    (2, 0)
], (180, 180, 190))

shotgun = Item("Shotgun", [
    (0, 0),
    (1, 0),
    (2, 0),
    (3, 0)
], (150, 150, 170))

handgun_ammo = Item("Handgun Ammo", [
    (0, 0),
    (0, 1)
], (210, 170, 70))

herb = Item("Green Herb", [
    (0, 0)
], (60, 180, 80))

first_aid = Item("First Aid", [
    (0, 0),
    (1, 0),
    (0, 1),
    (1, 1)
], (190, 70, 70))

class Inventory(object):
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.items = []

    def can_place(self, item, pos_x, pos_y):

        for x, y in item.shape:

            grid_x = pos_x + x
            grid_y = pos_y + y

            # Check boundaries
            if grid_x < 0 or grid_x >= self.width:
                return False

            if grid_y < 0 or grid_y >= self.height:
                return False

            # Check occupied cells
            for placed_item in self.items:
                for ix, iy in placed_item["item"].shape:

                    occupied_x = placed_item["x"] + ix
                    occupied_y = placed_item["y"] + iy

                    if grid_x == occupied_x and grid_y == occupied_y:
                        return False

        return True

    def place_item(self, item, x, y):

        if self.can_place(item, x, y):
            self.items.append({
                "item": item,
                "x": x,
                "y": y
            })

            return True

        return False


    def remove_item(self, placed_item):
        self.items.remove(placed_item)

def draw_inventory(screen, inventory, start_x, start_y):

    # Draw the empty inventory grid
    for y in range(inventory.height):
        for x in range(inventory.width):

            rect = pygame.Rect(
                start_x + x * CELL_SIZE,
                start_y + y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            pygame.draw.rect(screen, (45, 45, 45), rect)
            pygame.draw.rect(screen, (120, 120, 120), rect, 2)

    # Draw each item
    for placed_item in inventory.items:

        item = placed_item["item"]

        for x, y in item.shape:

            rect = pygame.Rect(
                start_x + (placed_item["x"] + x) * CELL_SIZE,
                start_y + (placed_item["y"] + y) * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            pygame.draw.rect(screen, item.colour, rect)
            pygame.draw.rect(screen, (20, 20, 20), rect, 2)

def draw_inventory(screen, inventory, start_x, start_y):

    # Draw the empty inventory grid
    for y in range(inventory.height):
        for x in range(inventory.width):

            rect = pygame.Rect(
                start_x + x * CELL_SIZE,
                start_y + y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            pygame.draw.rect(screen, (45, 45, 45), rect)
            pygame.draw.rect(screen, (120, 120, 120), rect, 2)

    # Draw each item
    for placed_item in inventory.items:

        item = placed_item["item"]

        for x, y in item.shape:

            rect = pygame.Rect(
                start_x + (placed_item["x"] + x) * CELL_SIZE,
                start_y + (placed_item["y"] + y) * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            pygame.draw.rect(screen, item.colour, rect)
            pygame.draw.rect(screen, (20, 20, 20), rect, 2)

inventory = Inventory(GRID_WIDTH, GRID_HEIGHT)

inventory.place_item(pistol, 0, 0)
inventory.place_item(shotgun, 2, 0)
inventory.place_item(herb, 1, 0)
inventory.place_item(first_aid, 4, 2)
inventory.place_item(handgun_ammo, 7, 0)

pygame.init()

inventory = Inventory(GRID_WIDTH, GRID_HEIGHT)

inventory.place_item(pistol, 0, 0)
inventory.place_item(shotgun, 2, 0)
inventory.place_item(herb, 1, 0)
inventory.place_item(first_aid, 4, 2)
inventory.place_item(handgun_ammo, 7, 0)

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Zomby - Inventory Test")

clock = pygame.time.Clock()

# Currently held item
held_item = None

# Original position and shape
original_x = 0
original_y = 0
original_shape = []

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Pick up or drop an item
        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mouse_x, mouse_y = event.pos

                grid_x = (mouse_x - 100) // CELL_SIZE
                grid_y = (mouse_y - 100) // CELL_SIZE

                # DROP ITEM
                if held_item is not None:

                    if inventory.can_place(held_item, grid_x, grid_y):
                        inventory.place_item(held_item, grid_x, grid_y)

                    else:
                        print("Can't place item there!")

                        # Restore original shape
                        held_item.shape = original_shape

                        # Restore original position
                        inventory.place_item(
                            held_item,
                            original_x,
                            original_y
                        )

                    held_item = None

                # PICK UP ITEM
                else:

                    for placed_item in inventory.items[:]:

                        item = placed_item["item"]

                        for x, y in item.shape:

                            item_x = placed_item["x"] + x
                            item_y = placed_item["y"] + y

                            if grid_x == item_x and grid_y == item_y:

                                held_item = item

                                original_x = placed_item["x"]
                                original_y = placed_item["y"]

                                # Save original shape
                                original_shape = item.shape.copy()

                                # Remove from inventory
                                inventory.remove_item(placed_item)

                                break

                        if held_item is not None:
                            break

        # ROTATE ITEM
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r and held_item is not None:
                held_item.rotate()

    # Get mouse position
    mouse_x, mouse_y = pygame.mouse.get_pos()

    grid_x = (mouse_x - 100) // CELL_SIZE
    grid_y = (mouse_y - 100) // CELL_SIZE

    screen.fill((25, 25, 25))

    # Draw inventory
    draw_inventory(screen, inventory, 100, 100)

    # Draw held item
    if held_item is not None:

        for x, y in held_item.shape:

            rect = pygame.Rect(
                100 + (grid_x + x) * CELL_SIZE,
                100 + (grid_y + y) * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            pygame.draw.rect(screen, held_item.colour, rect)
            pygame.draw.rect(screen, (255, 255, 255), rect, 2)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
