# Randomly generates places of interest in the world.

# This will be the basis of the game, it allows us to create a different experience every time you play!

# It's a work in progress. The inspiration is games like NEO Scavenger and Diablo.

import random

## Regions >> Areas >> Locations >> Tiles

## So Regions are large swathes of area, such as "British Columbia"

## Regions contain several AREAS which are like entirely contained little preloaded maps. These are very detailed.

## Areas are a bunch of prejoined Locations. For example, Vancouver or Richmond.

## Locations are what Areas are broken up into. Each location has it's own name, such as "The Empty Alley" or "The Arcade"

## Location cards indicate what resources or entities exist in that location.

## For example: 7 Eleven >> Provides Food, Water, May be attached to a gas station, employees

## Another example:

## Tiles are individual areas inside of that location. These tiles have individual features in detail.

## Of course this is just a very quick generalization so to get a skeleton of what we're doing here.


## In the future, each of these should have relevant weights. But maybe not defined here! I think their weights should
## Be defined in context, so based on what region it's being generated in.


## A map is created by defining

## Data types passed into the generator gives the map

## Map desired size ->> Small, Medium, Large, Extra-Large

## Number of Rooms

POINTS_OF_INTEREST = [ ## Terrain feature such as a statue, bridge, or encounter
    "statue", # A testament to something that happened here at some time. Historical monument. Depicts a deity, person or animal.
    "bridge", # Connects one places to the other.
]

ROADS = [
    "broken road", # Road is out for some reason.
    "road",  # Connects settlements.
    "intersection",  # Connects roads. Might have additional features such as blockages.
]

TERRAIN_FEATURES = [ ## Roads, open plains, rocky, sandy, muddy ground
    "plains",
    "rocky ground",
    "sand",
    "muddy ground",
    "gravel",
    "light forest",
    "dense forest"
]

WATER_FEATURES = [
    "pond",
    "river",
    "lake",
    "ocean"
]

HOUSE_TYPES = [
    "ruin",  # Destroyed building of some kind
    "camp", # Just a campfire and maybe a tent or a lean-to
    "shack", # The smallest of houses
    "shanty", # Makeshift house
    "RV", # A vehicle you can sleep in
    "cabin",
    "small house",
    "medium house",
    "large house",
    "apartment",
    "mansion",
    "mega-mansion"
]

STORE_TYPES = [
    "snack shack",
    "food truck",
    "small store",
    "medium store",
    "large store",
    "warehouse",
    "mall"
]

## TILE :: Wtf do I even mean by this???

## Okay, so in normal circumstances, we don't really think of things like this, but in DnD/TTRPG style games,
## Each person has their own "tile" so to say that they stand inside and threaten space for.

## in this tradition idea, a 'TILE' in this context is like a 5x5 ft square of space, that can be defined by a singe word.

## This is going to combine with some other stuff I have so I can procedurally generate some some interest buildings piece by piece
## As you explore it!!!


FLOOR_TYPES = [
    "marble",
    "maple hardwood",
    "metal",
    "stone",
    "grass",
    "concrete",
    "asphalt",
    "rubber",
    "vinyl",
    "carpet",
    "tile",
    "hardwood floor",
    "stone floor"
]

SCATTER_TYPES = [
    "closet",
    "countertop",
    "door"
]

WALL_TYPES = [
    "plywood",
    "hardwood",
    "scrap wood",
    "cardboard",
    "drywall",
    "concrete",
    "cobblestone",
    "brick",
    "tarp",
    "sticks",
]

ALL_TILE_TYPES = FLOOR_TYPES+SCATTER_TYPES+WALL_TYPES

class GameMap(object):
    ## the whole area that the game exists in
    def __init__(self):
        self.width = 0  ## Num blocks that make it up
        self.height = 0

class MapGenerator(object):
    def generate_map(self, min_width, max_width, min_height, max_height):
        pass

class Tile(object):
    def __init__(self):
        self.tile_type = "" ##
        self.obstructing = False
    def randomize(self):
        self.tile_type = random.choice(ALL_TILE_TYPES)
    def show_details(self):
        return self.__dict__

def generate_tile():
    t = Tile()
    t.tile_type = random.choice(ALL_TILE_TYPES)
    print (t.show_details())

def generate_room():
    min_height, max_height = 1, 2 ## Floor plan width and height. Walls will be added by system.
    min_width, max_width = 1, 3 ##
    r = Room()
def test_1():
    ## Try to create a random tile.
    t = Tile(name="basic tile")
    t.randomize()
    print(t.show_details())
    ## Should give some output

    ## End

if __name__ == "__main__":
    generate_tile()