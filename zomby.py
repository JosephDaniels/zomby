##"There is something written here."
from constant import *
import random

class Game_Manager(object):
    def __init__(self):
        self.survivors = []

    def show_survivors(self):
        for survivor in self.survivors:
            print (survivor.first_name + " " + survivor.last_name)
    def generate_random_male_name(self):
        name = random.choice(MASCULINE_FIRST_NAMES)
        return name
    def generate_random_female_name(self):
        name = random.choice(FEMININE_FIRST_NAMES)
        return name
    def generate_random_last_name(self):
        name = random.choice(LAST_NAMES)
        return name

    def add_new_survivor(self):
        first_name = self.generate_random_male_name()
        last_name = self.generate_random_last_name()
        survivor = Survivor(first_name = first_name, last_name = last_name)
        self.survivors.append(survivor)

class Survivor(object):
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        # Stats
        self.strength = -1
        self.dexterity = -1
        self.constitution = -1
        self.intelligence = -1
        self.wisdom = -1
        self.charisma = -1
        ## Health
        self.max_hp = -1
        self.current_hp = -1
        # Energy
        self.max_energy = -1
        self.current_energy = -1
        # Food and Drink
        self.hunger = -1
        self.thirst = -1
        # Mood
        self.current_moodles = None

def test():
    gm = Game_Manager()
    gm.add_new_survivor()
    gm.show_survivors()

if __name__ == "__main__":
    test()