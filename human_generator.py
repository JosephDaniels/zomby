from character_names import MASCULINE_NAMES, FEMININE_NAMES, LAST_NAMES, TITLES

import random

from character_names import generate_random_name

HAIR_COLOURS = [
    "black", "red", "auburn", "blond", "dark brown", "dirty blond", "strawberry", "white", "gray", "orange", "light brown"
]

EYE_COLOURS = [
    "black", "dark brown", "light brown", "light blue", "green", "orange"
]

SKIN_COLOURS = [
    "pale", "fair", "rosy", "light tan", "tanned", "dark tan", "brown", "dark brown", "black"
]

class Human(object):
    def __init__(self, name = ""):
        self.name = name

        self.strength, self.dexterity, self.constitution = -1,-1,-1
        self.intelligence, self.wisdom, self.charisma = -1,-1,-1

        self.current_hp, self.max_hp = -1,-1
        self.living = False

    def set_name(self, name):
        self.name = name
    def set_stats(self, stats):
        self.strength, self.dexterity, self.constitution, self.intelligence, self.wisdom, self.charisma = stats[0], stats[1], stats[2], stats[3], stats[4], stats[5]

    def set_current_hp(self, target):
        self.current_hp = target

    def set_max_hp(self, target):
        self.max_hp = target

    def check_living(self):
        if (self.current_hp<=0) and (self.current_hp>-10):
            self.conscious = False
        elif self.current_hp<= -10:
            self.living = False
        else:
            self.living = True
    def show_all(self):
        print (self.__dict__)
def roll_stats(debug = False):
    attributes = []
    for stat in range(6):
        dice = []
        for dice_group in range(4): # 4 dice per attribute in heroic generation
            num = random.randint(1,6)
            dice.append(num)
        dice.sort()
        dice.pop(0)
        result = sum(dice)
        attributes.append(result)
        if debug == True:
            print (dice, result)
    if debug == True:
        print (attributes)
    return attributes

def generate_human():
    h = Human()
    name = generate_random_name(debug=False)
    stats = roll_stats(debug=False)
    h.set_stats(stats)
    h.set_name(name)
    h.set_current_hp(target=6)
    h.set_max_hp(target=6)
    h.check_living()
    h.show_all()
def test_1():
    ## Make a basic character
    generate_human()

if __name__ == "__main__":
    test_1()