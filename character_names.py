# This thing has a dictionary that includes tags

# This dictionary is always getting updates with new names. Check back often.

MASCULINE_NAMES = [
    "Alex", "Arthur", "Ash", "Anthony", "Andy", "Andrew", "Archer",
    "Bartholomew", "Billy", "Bob", "Bobby", "Brendan", "Brent",
    "Caleb", "Carl", "Carlos", "Christopher", "Chris", "Corey", "Crispin", "Curtis",
    "Damon", "Davis", "David", "Dan", "Daniel", "Dolt", "Drayton", "Drew",
    "Eric", "Edward",
    "Frank", "Franklin",
    "Greg", "Gregory", "George",
    "Hunter",
    "Isaac", "Ivan",
    "James", "John", "Jonny",  "Jose",
    "Kelvin",
    "Lester",
    "Malcolm","Mike","Michael","Martin",
    "Nick", "Nicholas", "Nigel",
    "Oliver","Oscar",
    "Philip",
    "Quentin",
    "Ralph",
    "Robert",
    "Steve", "Samuel",
    "Travis", "Trent",
    "Ulysses",
    "Vincent",
    "Xavier",
    "Yoric",
    "Zack"
]

NON_BINARY_NAMES = [
    "Sam", "Jordan", "Shelly", "Joey", "Dakota",
]
    
FEMININE_NAMES = [
    "Alexa", "Aliah", "Alison", "Alita", "Andrea", "Anna", "Ashley",
    "Betty", "Bessie", "Barbara", "Brenda", "Bethany", "Beatrice", "Belle",
    "Catherine", "Cathy", "Christa", "Christina", "Celina", "Cindy"
    "Daniella", "Dorothy", "Delilah", "Dahlia",
    "Edith", "Elvira", "Emily", "Evelyn",
    "Felicia", "Fredrika",
    "Glinda",
    "Hilda", "Helena",
    "Ingrid",
    "Josephine", "Jane",
    "Kate", "Karen",
    "Liliana", "Lily",
    "Megan", "Melinda",
    "Natalie", "Natasha",
    "Ophelia", "Olivia",
    "Penelope", "Penny",  "Princess",
    "Queen", "Queenie",
    "Rachel", "Rebecca",
    "Sarah", 'Shelby', "Stella", "Sylvia",
    "Talia", "Triss", "Tessa",
    "Ursula",
    "Violet", "Vanessa",
    "Wilma",  # Lol
    "Wendy",  # lold again
    "Xena",
    "Zandria", "Zelda"
]

LAST_NAMES = [
    "Ashborn",
    "Bristleback",
    "Bloodhand",
    "Craterkeep",
    "Dangerstep",
    "Deadwalker",
    "Eagereye",
    "Fleetfoot",
    "Greencloak", "Graves",
    "Highhold", "Hollow",
    "Ignite",
    "Killer", "Keeper",
    "Listener", "Lethal",
    "Morose",
    "Nightwalker", "Nightwatch", "Nightshade",
    "Orderly",
    "Primrose",
    "Quaint-Cottage",
    "Risen", "Redroad",
    "Silverhand",
    "Stalker",
    "Tri-Leaf",
    "Ultimatum",
    "Victorious", "Vicious"
    "Yellowback",
    "Zealous"
]

# Eventually, I want to have a system like this, which allows tags by title. For now, we're keeping it simple.


#     "Artist" : {
#         "category": "occupation",
#         "alignment": "neutral",
#         "effect": "creativity_bonus",
#         "description": "Creator of new things."
#     },
#     "Athlete": {
#         "category": "occupation",
#         "alignment": "neutral",
#         "effect": "athletics_bonus",
#         "description": "Natural talent at physical activity."
#     },
#     "Alluring": {
#         "category": "description",
#         "alignment": "positive",
#         "effect": "charisma_bonus",
#         "description": "People are naturally drawn to you."
#     }
# }

TITLES = [
    "Artist", "Athlete", "Alluring", "Aspirant", "Audacious",
    "Burglar", "Bombastic", "Bloodthirsty", "Broken",
    "Catlike", "Chicken Chaser", "Cowardly", "Cold",
    "Dastardly", "Dedicated", "Devious", "Devil", "Dark",
    "Evil", "Elegant", "Egregious", "Elevated", "Effervescent",
    "Fat", 'Fiersome', "Fierce", "Fiery", "Fearful", "Forgetful"
    "Gluttonous", "Greedy"
    "Heavy", "Heathenous",
    "Intelligent", "Irritable", "Indomitable",
    "Joyous",
    "Kill-Hungry",
    "Listless", "Lucky", "Loved", "Leader", "Lustful", "Lecherous",
    "Mockingbird",
    "Nightstalker",
    "Observant", "Outgoing",
    "Perceptive", "Psycho",
    "Quarrelsome",
    "Recidivist",
    "Surly", "Strong", "Stupid", "Smarmy", "Strong-Willed"
    "Tough", "Trampled",
    "Unloved",
    "Violent",
    "Wizard", "Welcoming", "Worthless", "Weakling",
    "Yakmouth", "Yes-Person",
    "Zealot"
]
## Testing stuff

import random
def get_random_name():
    ALL_NAMES = MASCULINE_NAMES + FEMININE_NAMES + NON_BINARY_NAMES

    names = []
    for x in range(10):
        names.append(random.choice(ALL_NAMES))

    print (names)

def test_1():
    get_random_name()
def poll_names():
    num_masculine_names = 0
    num_feminine_names = 0
    num_non_binary_names = 0

    for name in MASCULINE_NAMES:
        num_masculine_names+=1
    for name in FEMININE_NAMES:
        num_feminine_names+=1
    for name in NON_BINARY_NAMES:
        num_non_binary_names+=1

    print("There are %s masculine names, %s feminine names and %s non binary names." % (
    num_masculine_names, num_feminine_names, num_non_binary_names))

def test_2():
    poll_names()

def test_3():
    debug = True
    ## Put it all together now...
    full_name = ""
    first_name = ""
    last_name = ""
    title = ""
    genders = ["male", "female", "nonbinary"] ## Not all encompassing!
    gender_choice = random.choice(genders)
    if gender_choice == "male":
        if debug == True: print("male name...")
        first_name = random.choice(MASCULINE_NAMES)
    if gender_choice == "female":
        if debug == True: print("female name...")
        first_name = random.choice(FEMININE_NAMES)
    if gender_choice == "nonbinary":
        if debug == True: print("enby name...")
        first_name == random.choice(NON_BINARY_NAMES)
    last_name = random.choice(LAST_NAMES)
    title = random.choice(TITLES)
    full_name = "%s %s the %s" % (first_name, last_name, title)

    print (full_name)

def test_4():
    # Something broke with non binary names, gotta fix it...

    name = random.choice(NON_BINARY_NAMES)
    print(name)

def generate_random_name(gender_choice="any", give_title=False, debug=False):
    # Initializing...
    genders = ["male", "female", "non_binary"]  ## Not all encompassing!
    full_name = ""
    first_name = ""
    last_name = ""
    title = ""

    if gender_choice == "any":
        gender_choice = random.choice(genders)
    if gender_choice == "male":
        if debug == True: print("male name...")
        first_name = random.choice(MASCULINE_NAMES)
    if gender_choice == "female":
        if debug == True: print("female name...")
        first_name = random.choice(FEMININE_NAMES)
    if gender_choice == "non_binary":
        if debug == True: print("enby name...")
        first_name = random.choice(NON_BINARY_NAMES)
    last_name = random.choice(LAST_NAMES)
    if give_title == True:
        title = random.choice(TITLES)
        full_name = "%s %s the %s" % (first_name, last_name, title)
    else:
        full_name = "%s %s" % (first_name, last_name)
    return full_name

def test_5():
    name = generate_random_name()
    print (name)

def test_6():
    names = []
    for n in range(10):
        name = generate_random_name(debug=True)
        names.append(name)
    print (names)

## MAIN TEST LOOP

## Put stuff down here if you wanna run it!

if __name__ == "__main__":
    test_6()