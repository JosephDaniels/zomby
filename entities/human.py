class Human(object):
    def __init__(self, name = ""):
        self.name = name

        # Identity / Appearance
        self.gender = None
        self.hair_colour = None
        self.eye_colour = None
        self.skin_colour = None
        self.height, self.weight = None, None

        self.strength, self.dexterity, self.constitution = -1,-1,-1
        self.intelligence, self.wisdom, self.charisma = -1,-1,-1

        # Needs
        self.hunger, self.thirst, self.sleep = -1, -1, -1
        self.current_hp, self.max_hp = -1,-1
        self.living, self.conscious = False, False
    def set_stats(self, stats):
        self.strength, self.dexterity, self.constitution, self.intelligence, self.wisdom, self.charisma = stats[0], stats[1], stats[2], stats[3], stats[4], stats[5]
    def check_living(self):
        if self.current_hp <= -10:
            self.living = False
            self.conscious = False
        elif self.current_hp <= 0:
            self.living = True
            self.conscious = False
        else:
            self.living = True
            self.conscious = True
    def get_height_string(self):
        feet = self.height // 12
        inches = self.height % 12
        return "%d' %d\"" % (feet, inches)
    def get_modifier(self, attribute):
        score = getattr(self, attribute)
        return (score - 10) // 2
    def show_all(self):
        print (self.__dict__)