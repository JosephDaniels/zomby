##"There is something written here."
from constant import *
import random
from character_names import MASCULINE_NAMES, FEMININE_NAMES, NON_BINARY_NAMES, TITLES, LAST_NAMES

class Survivor(object):
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        # CHaracter Attributes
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
        # Status
        self.living = False

    def __repr__(self):
        return f'Full name: {self.first_name} {self.last_name}'\
               f' Max HP: {self.max_hp} Current HP {self.current_hp}'\
               f' ATTRIBUTES: Strength-{self.strength} Dexterity-{self.dexterity} Constitution-{self.constitution}'\
               f' Intelligence-{self.intelligence} Wisdom-{self.wisdom} Charisma-{self.charisma}' \

class Game_Manager(object):
    def __init__(self):
        self.survivors = []

    def populate(self, pop_count = 100):
        for num in range(pop_count):
            name = NAMES[0]+str(num)
            s = Survivor(name)

    def show_survivors(self):
        for survivor in self.survivors:
            print (survivor)

    def generate_random_attributes(self, setting="heroic"):
        attribute_totals = []
        if setting == "heroic":
            for attribute in range(6): # Str, Dex, Con, Int, Wis, Cha
                dice = []
                for x in range(4): # Roll 4 dice
                    result = random.randint(1,6) # Result from 1-6 like a d6
                    dice.append(result)
                dice.sort() # Sorts lowest to highest
                dice.pop(0) # Removes the lowest
                attribute_result = sum(dice) #Result of the 3 Greatest Dice
                attribute_totals.append(attribute_result)
        elif setting == "normal":
            for attribute in range(6): # Str, Dex, Con, Int, Wis, Cha
                dice = []
                for x in range(3): # Roll 3 dice
                    dice.append(random.randint(1,6))
                attribute_totals.append(sum(dice))
        else: # Something weird happeneded
            pass
        return attribute_totals
    def create_new_random_survivor(self):
        gender_dice = random.randint(1,3)
        if gender_dice == 1: #Male name
            first_name = random.choice(MASCULINE_NAMES)
        elif gender_dice == 2: #Female name
            first_name = random.choice(FEMININE_NAMES)
        else:
            first_name = random.choice(NON_BINARY_NAMES)
        last_name = random.choice(LAST_NAMES)
        survivor = Survivor(first_name=first_name,last_name=last_name)
        self.add_new_survivor(survivor) # Creates a blank character sheet
        random_attributes = self.generate_random_attributes(setting="heroic") ## Rolls attributes
        survivor.strength = random_attributes[0]
        survivor.dexterity = random_attributes[1]
        survivor.constitution = random_attributes[2]
        survivor.intelligence = random_attributes[3]
        survivor.wisdom = random_attributes[4]
        survivor.charisma = random_attributes[5]
        ## Make them alive
        survivor.max_hp= 6
        survivor.current_hp = survivor.max_hp
        survivor.living = True

    def add_new_survivor(self, target):
        self.survivors.append(target)
def test():
    ## NOT WORKING
    gm = Game_Manager()
    num_survivors = 1
    for x in range(num_survivors):
        gm.create_new_random_survivor()
    gm.show_survivors() # Shows the one person

if __name__ == "__main__":
    test()