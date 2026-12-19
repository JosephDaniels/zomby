from character_names import MASCULINE_NAMES, FEMININE_NAMES, LAST_NAMES, TITLES

import random
import os
import re
import json

def save_character(human):
    os.makedirs("characters", exist_ok=True)

    filename = re.sub(
        r"[^a-zA-Z0-9_-]",
        "_",
        human.name.strip()
    )

    if not filename:
        filename = "unnamed_character"

    filepath = os.path.join("characters", filename + ".json")

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(vars(human), file, indent=4)

    print("Character saved to:", filepath)

from character_names import generate_random_name
from point_buy import choose_point_buy
from human import Human
from constant import HAIR_COLOURS, EYE_COLOURS, SKIN_COLOURS, BONUS_EYE_COLOURS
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

def generate_random_human():
    h = Human()
    name = generate_random_name(debug=False)
    stats = roll_stats(debug=False)
    h.set_stats(stats)
    h.name = name
    h.current_hp = 6
    h.max_hp = 6
    h.check_living()
    h.show_all()
    return h


def test_1():
    ## Make a basic character
    generate_random_human()

def choose_gender(human):
    while True:
        gender = input("What is your chosen gender? (m,f,other)")
        if gender.lower() == "m":
            print("You choose to be a boy.")
            human.gender= "male"
            return
        elif gender.lower() == "f":
            print("You choose to be a girl.")
            human.gender = "female"
            return
        elif gender == "other":
            other_gender_choice = input("Transgender Male, Transgender Female, Non-Binary or Agender? (tgm/tgf/nb/ag)")
            if other_gender_choice == "tgm":
                human.gender = "transgender male"
                return
            elif other_gender_choice == "tgf":
                human.gender = "transgender female"
                return
            elif other_gender_choice == "nb":
                human.gender = "non-binary"
                return
            elif other_gender_choice == "ag":
                human.gender = "agender"
                return
        else:
            print("Got an invalid entry. Try again. Type an option from inside the (brackets).")

def choose_hair_colour(human):
    while True:
        hair_colour_choice = input("What colour is your hair? (%s)" % HAIR_COLOURS)
        if hair_colour_choice in HAIR_COLOURS:
            print ("Found %s in valid hair colours." % hair_colour_choice)
            human.hair_colour = hair_colour_choice
            print("Your hair colour is now %s" % (hair_colour_choice))
            return
        else:
            print ("Try again.")

def choose_eye_colour(human):
    while True:
        eye_colour_choice = input("What eye colour do you have? (%s)" % EYE_COLOURS)
        if eye_colour_choice in EYE_COLOURS:
            print ("Found %s in valid eye colours." % eye_colour_choice)
            human.eye_colour = eye_colour_choice
            print ("Your eye colour is now %s" % (eye_colour_choice))
            return
        else:
            print ("Try again.")

def choose_skin_colour(human):
    while True:
        skin_colour_choice = input("What is your chosen skin colour? (%s)" % SKIN_COLOURS)
        if skin_colour_choice in SKIN_COLOURS:
            print("Found %s in valid skin colours." % skin_colour_choice)
            human.skin_colour = skin_colour_choice
            print("Your skin colour is now %s" % (skin_colour_choice))
            return
        else:
            print("Try again.")

def choose_height(human):
    while True:
        height_choice = input('How tall is your character? (Min: 4" Max: 7"): ')

        try:
            # Split feet and inches
            if '"' in height_choice:
                feet, inches = height_choice.split('"')
                feet = int(feet)
                inches = int(inches) if inches else 0

                total_inches = (feet * 12) + inches

            else:
                # Allow decimal feet
                total_inches = float(height_choice) * 12

            if 48 <= total_inches <= 84:
                human.height = total_inches
                print("Height accepted!")
                return

            else:
                print("Height must be between 4 and 7 feet.")

        except ValueError:
            print('Invalid input. Try something like 5"6 or 5.5.')

def choose_weight(human):
    while True:
        weight_choice = input('How much does your character weigh in lbs? (Min: 30 Max: 400): ')
        try:
            weight_choice = float(weight_choice)
            if 30 <= weight_choice <= 400:
                human.weight = weight_choice
                print("Weight accepted!")
                return
            else:
                print("Weight must be between 30 and 400 lbs.")
        except ValueError:
            print("Invalid input. Please enter a number.")
def choose_character_identity_details(human):
    ## All of these create loops, so be careful.
    choose_gender(human)  ## ~Gender~ Loop
    choose_skin_colour(human)
    choose_height(human)
    choose_weight(human)
    choose_hair_colour(human)
    choose_eye_colour(human)
def choose_stats_manually(human):
    attributes = ["strength", "dexterity", "constitution",
                  "intelligence", "wisdom", "charisma"]

    for att in attributes:
        while True:
            answer = input("How much %s do you have? " % att)

            try:
                number = int(answer)

                if 1 <= number <= 20:
                    human.__dict__[att] = number
                    print("%s set to %s." % (att, number))
                    break
                else:
                    print("Target is out of range. Please enter a number between 1 and 20.")

            except ValueError:
                print("That is not an integer. Please try again.")

    print("All attributes successfully assigned!")


def assign_rolled_stats(human, stats):

    attributes = {
        1: "Strength",
        2: "Dexterity",
        3: "Constitution",
        4: "Intelligence",
        5: "Wisdom",
        6: "Charisma"
    }

    assigned = {}

    for stat in stats:

        while True:

            print("\nCurrent roll:", stat)

            for number, attribute in attributes.items():
                if attribute in assigned:
                    print(f"{number}. {attribute}: {assigned[attribute]}")
                else:
                    print(f"{number}. {attribute}: Unassigned")

            answer = input(
                f"\nWhere would you like to assign {stat}? (1-6): "
            )

            try:
                answer = int(answer)

                if answer not in attributes:
                    print("Please choose a number between 1 and 6.")
                    continue

                attribute = attributes[answer]

                if attribute in assigned:
                    print("That attribute has already been assigned!")
                    continue

                assigned[attribute] = stat
                break

            except ValueError:
                print("Please enter a valid number.")

    # Transfer the finished attributes to the Human object
    human.set_stats([
        assigned["Strength"],
        assigned["Dexterity"],
        assigned["Constitution"],
        assigned["Intelligence"],
        assigned["Wisdom"],
        assigned["Charisma"]
    ])

    print("\nAttributes successfully assigned!")
    return

def roll_classic_style(human):
    while True:
        stats = roll_stats()

        answer = input(
            "You rolled (%s). Would you like to: "
            "1) Keep the stats and continue. "
            "2) Re-Roll the stats: " % stats
        )

        if answer == "1":
            assign_rolled_stats(human, stats)
            return  # Exit after assigning all six attributes

        elif answer == "2":
            continue  # Generate another set of six stats

        else:
            print("Invalid choice. Enter 1 or 2.")
def choose_roll_or_point_buy(human):

    while True:
        answer = input(
            "Would you like to roll a classic "
            "or point buy character? (classic/point buy): "
        ).lower().strip()

        if answer == "classic":
            roll_classic_style(human)
            return

        elif answer == "point buy":
            if choose_point_buy(human, budget=25):
                print("Character attributes assigned!")
                human.show_all()
                return
            else:
                print("Character creation cancelled.")
                return

        else:
            print("Invalid choice. Try again.")
def choose_stats(human):
    while True:
        answer = input("Would you like to enter your attributes manually or generate them? (manual/generate)")
        if answer == "manual":
            choose_stats_manually(human)
            return
        elif answer == "generate":
            choose_roll_or_point_buy(human)
            return
        else:
            print ("Try that again. Please choose an answer from inside the brackets.")

def test_3():
    ## Debugging height and weight
    h = Human()
    looping = True
    while looping:
        choose_weight(h)
        choose_height(h)
        return h

def test_4():
    human = Human()
    if choose_point_buy(human, budget=25):
        print("Character attributes assigned!")
        human.show_all()
    else:
        print("Character creation cancelled.")
def create_character(): #Basic character creator wizard
    print ("""
    This wizard is designed to help you create characters quickly and easily in the
    Brain Rot Roleplaying Game System.
    """)
    human = Human()
    name = input("What is your character's name?")
    print ("Your name is: "+name)
    human.name = name
    looping = True
    while looping:
        choose_stats(human)
        choose_character_identity_details(human)       ## Character Identity Details Loop
        ## Character Details Loop
        save_character(human)
        return human

def generate_random_gender():
    dice_roll = random.randint(1,100)
    if dice_roll == 1:
        choices = ["transgender male", "transgender female", "non-binary", "agender"]
    else:
        choices = ["male","female"]
    choice = random.choice(choices)
    return choice

def generate_random_height():
    return random.randint(48, 84)
def generate_random_weight():
    choice = random.randint(30,400)
    return choice
def randomize_character_appearance(human):
    human.gender = generate_random_gender()
    human.skin_colour = random.choice(SKIN_COLOURS)
    human.hair_colour = random.choice(HAIR_COLOURS)
    human.eye_colour = random.choice(EYE_COLOURS)
    human.height = generate_random_height()
    human.weight = generate_random_weight()
def randomize_character(human):
    human.name = generate_random_name()
    randomize_character_appearance(human)
    human.set_stats(roll_stats())
def generate_random_human():
    human = Human()
    randomize_character(human)
    human.current_hp, human.max_hp = 6, 6
    human.check_living()
    return human

def test_5(): # Make multiple humans
    for x in range(20):
        human = generate_random_human()
        human.show_all()

if __name__ == "__main__":
   character = create_character()
   character.show_all()


