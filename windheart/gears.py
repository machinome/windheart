"""The worm and the two reels it turns. Every gear is BOSL2's."""
from solid2 import circle, cylinder, rotate_extrude, square
from solid2.extensions.bosl2 import gears

from machinome.material import Color
from machinome.motion.joints import Revolute
from machinome.node.solid2 import Solid2Node
from machinome.parameters import Angle, Flag

from . import parameters as p

BORE = p.SHAFT / 2 + p.FIT


class Worm(Solid2Node):
    """Driven by the wind, it turns both reels at once."""

    color = Color('#d94e32')
    turn = Revolute(axis=(0, 1, 0))

    def render(self):
        thread = gears.worm(mod=p.MODULE, d=p.WORM_DIAMETER, starts=p.STARTS,
                            l=p.WORM_LENGTH, backlash=0.2)
        neck = cylinder(r=p.SHAFT + p.WALL, h=p.NECK_LENGTH, _fn=64)
        neck = neck.translate([0, 0, -p.WORM_LENGTH / 2 - p.NECK_LENGTH + 1])
        bore = cylinder(r=BORE, h=200, center=True, _fn=48)
        return (thread + neck - bore).rotate([90, 0, 0])


class Reel(Solid2Node):
    """One part: a central gear for the worm, a herringbone gear above and below
    for the other reel, and the hubs that join them."""

    left = Flag(False)
    worm_phase = Angle(0)           # sets the central teeth against the worm
    herringbone_phase = Angle(0)    # and the others against the other reel
    turn = Revolute(axis=(0, 0, 1))

    def render(self):
        central = gears.worm_gear(
            mod=p.MODULE, teeth=p.CENTRAL_TEETH, worm_diam=p.WORM_DIAMETER,
            worm_starts=p.STARTS, crowning=0.6).rotate(self.worm_phase)
        herringbone = gears.spur_gear(
            mod=p.HERRINGBONE_MODULE, teeth=p.HERRINGBONE_TEETH,
            thickness=p.HERRINGBONE_THICKNESS, herringbone=True, backlash=0.1, slices=5,
            helical=p.HERRINGBONE_ANGLE * (1 if self.left else -1),
        ).rotate(self.herringbone_phase)
        reel = central + self.hub()
        for side in 1, -1:
            reel += herringbone.translate(
                [0, 0, side * (p.HERRINGBONE_HEIGHT + p.HERRINGBONE_THICKNESS / 2)])
        crank = p.CRANK if self.left else -p.CRANK
        axle = cylinder(r=BORE, h=200, center=True, _fn=48)
        return reel - axle - axle.translate([crank, 0, 0])

    def hub(self):
        """Turned to follow the worm's outside, so that it passes by."""
        height = p.HERRINGBONE_HEIGHT + 1
        around_worm = circle(r=p.WORM_DIAMETER / 2 + p.MODULE + p.CLEARANCE, _fn=32)
        profile = (square([p.DISTANCE - 5, 2 * height]).translate([0, -height])
                   - around_worm.translate([p.DISTANCE, 0]))
        return rotate_extrude(_fn=96)(profile)
