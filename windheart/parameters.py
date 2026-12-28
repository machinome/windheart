"""Windheart's numbers, in millimetres and degrees. Most are those of 2022."""
from math import cos, radians, sin, sqrt

# gears
MODULE = 3
STARTS = 3                      # threads of the worm
CENTRAL_TEETH = 40
HERRINGBONE_TEETH = 60
LEAD_ANGLE = 10
HERRINGBONE_ANGLE = 30
WORM_LENGTH = 40
NECK_LENGTH = 10                # collar on the worm
HERRINGBONE_THICKNESS = 10
HERRINGBONE_HEIGHT = 32         # from the middle of a reel to its herringbone gears
APART = 1.6                     # added to the theoretical distance: July 2023

WORM_DIAMETER = MODULE * STARTS / sin(radians(LEAD_ANGLE))
#: From the worm's axis to a reel's.
DISTANCE = (WORM_DIAMETER + MODULE * CENTRAL_TEETH / cos(radians(LEAD_ANGLE))) / 2 + APART
#: Two equal herringbone gears meet half way, over the worm.
HERRINGBONE_MODULE = 2 * DISTANCE * cos(radians(HERRINGBONE_ANGLE)) / HERRINGBONE_TEETH

# rods and shafts
SHAFT = 8                       # diameter of every rod and shaft
FIT = 0.1                       # all round, where one part goes into another
CRANK = 50
ROD_LENGTH = 400
ROD_THICKNESS = 13
INNER_RODS = 62                 # height of the left-hand rods
OUTER_RODS = INNER_RODS + ROD_THICKNESS + 1     # the right-hand ones pass outside

# bearings, size 608
BEARING_DIAMETER = 22
BEARING_WIDTH = 7

# case
WALL = 3
CLEARANCE = 1.5

# pump
PUMP_LENGTH = 143
PUMP_TRAVEL = 121
HANDLE_LENGTH = 53.5
LEAST_TRAVEL = 10


def reach(turn):
    """How far along the pump's axis the rods hold the cross pin."""
    a = radians(turn)
    return CRANK * sin(a) + sqrt(ROD_LENGTH ** 2 - (DISTANCE - CRANK * cos(a)) ** 2)


#: Where the pump stands, for its handle to be LEAST_TRAVEL out at the shortest.
PUMP_AT = min(reach(t / 10) for t in range(3600)) - LEAST_TRAVEL - HANDLE_LENGTH - PUMP_LENGTH
