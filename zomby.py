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

    def generate_random_attributes(self, setting="heroic"):
        attribute_totals = []
        if setting == "heroic":
            for attribute in range(6): # Str, Dex, Con, Int, Wis, Cha
                dice = []
                for x in range(4): # Roll 4 dice
                    result = random.randint(1,6)
                    dice.append(result)
                dice.sort() # Sorts lowest to highest
                dice.pop(0) # Removes the lowest
                attribute_result = sum(dice)
                attribute_totals.append(attribute_result)
        elif setting == "normal":
            for attribute in range(6): # Str, Dex, Con, Int, Wis, Cha
                dice = []
                for x in range(3): # Roll 4 dice
                    dice.append(random.randint(1,6))
                attribute_totals.append(sum(dice))
        else: # Something weird happeneded
            pass
        return attribute_totals


    def create_new_random_survivor(self):
        coin_flip = random.randint(1,2)
        if coin_flip == 1: #Male name
            first_name = self.generate_random_male_name()
        if coin_flip == 2: #Female name
            first_name = self.generate_random_female_name()
        last_name = self.generate_random_last_name()

        survivor = Survivor(first_name=first_name,last_name=last_name, char_attribs=random_attributes)
        random_attributes = self.generate_random_attributes(setting="heroic")
        self.update_character_attributes(survivor, random_attributes)

        self.add_new_survivor(survivor)

    def add_new_survivor(self, target):
        self.survivors.append(target)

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
    gm.create_new_random_survivor()
    gm.show_survivors()

if __name__ == "__main__":
    test()