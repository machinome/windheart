"""The belt-shaped case round the central gears, with a bearing at each end of
the worm's shaft."""
from solid2 import cube, cylinder

from machinome.material import Color
from machinome.node.solid2 import Solid2Node

from . import parameters as p

GEAR_RADIUS = 66                # outside of the central gear
HEIGHT = 25
#: From the worm's middle to the outside of the end walls.
DEPTH = p.WORM_LENGTH / 2 + p.NECK_LENGTH + 2 * p.CLEARANCE


class Case(Solid2Node):
    color = Color('#b9c4b4')

    def render(self):
        t, c = p.WALL, p.CLEARANCE
        d, r = p.DISTANCE + c, GEAR_RADIUS + c
        outside = cube([2 * (d + t), 2 * DEPTH, HEIGHT], center=True)
        inside = cube([2 * d, 2 * (DEPTH - t), HEIGHT + 2], center=True)
        for side in 1, -1:
            outside += cylinder(r=r + t, h=HEIGHT, center=True, _fn=180).translate([side * (d + t), 0, 0])
            inside += cylinder(r=r, h=HEIGHT + 2, center=True, _fn=180).translate([side * d, 0, 0])
        case = outside - inside
        for turn in 90, -90:
            case += self.holder().rotate([turn, 0, 0])
        shaft = cylinder(r=p.SHAFT / 2 + c, h=200, center=True, _fn=48)
        return case - shaft.rotate([90, 0, 0])

    def holder(self):
        """A cup that keeps a bearing against the end wall."""
        seat = p.BEARING_DIAMETER / 2 + p.FIT
        width = p.BEARING_WIDTH + 0.4
        cup = cylinder(r=seat + p.WALL, h=width + p.WALL + 0.5, _fn=96).translate([0, 0, DEPTH - 0.5])
        cup -= cylinder(r=seat, h=width, _fn=96).translate([0, 0, DEPTH])
        return cup - cylinder(r=seat - p.WALL, h=50, _fn=96).translate([0, 0, DEPTH])
