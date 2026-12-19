
import random

## Room legend

WALL = "#"
FLOOR = "."
DOOR = "D"

##  WALL = "#"
## FLOOR = "."
## DOOR = "D"
def generate_room(min_x, max_x, min_y, max_y, doors=1):

    room_width = random.randint(min_x, max_x)
    room_height = random.randint(min_y, max_y)

    room = []

    # Generate walls and floors
    for y in range(room_height):
        row = []

        for x in range(room_width):

            if x == 0 or x == room_width - 1:
                row.append(WALL)

            elif y == 0 or y == room_height - 1:
                row.append(WALL)

            else:
                row.append(FLOOR)

        room.append(row)

    # Handle doors
    possible_doors = []

    # Top and bottom walls
    for x in range(1, room_width - 1):
        possible_doors.append((x, 0))
        possible_doors.append((x, room_height - 1))

    # Left and right walls
    for y in range(1, room_height - 1):
        possible_doors.append((0, y))
        possible_doors.append((room_width - 1, y))

    # Place doors
    for i in range(min(doors, len(possible_doors))):
        door = random.choice(possible_doors)

        x, y = door
        room[y][x] = DOOR

        possible_doors.remove(door)

    return room

def test_1():
    room = generate_room(6, 10, 6, 10, doors=3)

    for row in room:
        print("".join(row))

if __name__ == "__main__":
    test_1()