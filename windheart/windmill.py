"""Windheart: the wind turns a worm, the worm turns two reels, and four rods
work a pump. Designed by Luis Fagundes in July 2022."""
from machinome.material import Color
from machinome.math import asin, cos, sin, sqrt
from machinome.motion.joints import Orbit, Prismatic, Revolute
from machinome.node.assembly import AssemblyNode
from machinome.simulation import Driver

from . import parameters as p
from .case import DEPTH, Case
from .gears import Reel, Worm
from .pump import PumpBody, PumpHandle
from .rods import Bearing, Rod, Shaft

RATIO = p.STARTS / p.CENTRAL_TEETH
HANDLE_AT = p.PUMP_AT + p.PUMP_LENGTH
PIN_AT = HANDLE_AT + p.HANDLE_LENGTH    # the cross pin, with the handle pushed in
CRANK_AT = p.DISTANCE - p.CRANK         # a crank pin at rest, from the pump's axis
Z = (0, 0, 1)


def lean(side):
    """The angle at which a rod reaches from its crank to the pump's axis."""
    def law(reel, rod):
        return lambda turn: side * asin((p.DISTANCE - p.CRANK * cos(turn)) / p.ROD_LENGTH)
    return law


def stroke(reel, moved):
    """How far out the rods hold the handle."""
    return lambda turn: (
        p.CRANK * sin(turn) - PIN_AT
        + sqrt(p.ROD_LENGTH ** 2 - (p.DISTANCE - p.CRANK * cos(turn)) ** 2))


class Arm(AssemblyNode):
    """A connecting rod with its two bearings."""

    rod = Rod()
    bearings = Bearing().repeat(2)

    def render(self):
        for bearing, y in zip(self.bearings, (0, p.ROD_LENGTH)):
            bearing.translate([0, y, p.ROD_THICKNESS / 2])


class Windheart(AssemblyNode):

    wind = Driver(default=1, range=(0, 3))

    worm = Worm()
    left = Reel(left=True, worm_phase=-2.3)
    right = Reel(worm_phase=6.8, herringbone_phase=3)
    case = Case()
    worm_shaft = Shaft(length=160)
    worm_bearings = Bearing().repeat(2)
    axles = Shaft(length=110).repeat(2)
    left_crank = Shaft(length=2 * (p.INNER_RODS + p.ROD_THICKNESS),
                       orbit=Orbit(axis=Z, at=(-p.DISTANCE, 0, 0)))
    right_crank = Shaft(length=2 * (p.OUTER_RODS + p.ROD_THICKNESS),
                        orbit=Orbit(axis=Z, at=(p.DISTANCE, 0, 0)))
    left_arms = Arm(lean=Revolute(axis=Z, at=(-CRANK_AT, 0, 0)),
                    orbit=Orbit(axis=Z, at=(-p.DISTANCE, 0, 0))).repeat(2)
    right_arms = Arm(lean=Revolute(axis=Z, at=(CRANK_AT, 0, 0)),
                     orbit=Orbit(axis=Z, at=(p.DISTANCE, 0, 0))).repeat(2)
    pump = PumpBody()
    handle = PumpHandle()
    cross_pin = Shaft(length=2 * (p.OUTER_RODS + p.ROD_THICKNESS),
                      travel=Prismatic(axis=(0, 1, 0)))

    wind.drives(worm.turn, rate=360)            # a turn a second
    worm.turn.drives(right.turn, ratio=RATIO)
    worm.turn.drives(left.turn, ratio=-RATIO)
    left.turn.drives(left_crank.orbit)
    left.turn.drives(left_arms.orbit)
    left.turn.drives(left_arms.lean, law=lean(-1))
    right.turn.drives(right_crank.orbit)
    right.turn.drives(right_arms.orbit)
    right.turn.drives(right_arms.lean, law=lean(1))
    left.turn.drives(handle.travel, law=stroke)
    left.turn.drives(cross_pin.travel, law=stroke)

    def render(self):
        self.left.color, self.right.color = Color('#4f7f95'), Color('#d9a441')
        self.left.translate([-p.DISTANCE, 0, 0])
        self.right.translate([p.DISTANCE, 0, 0])
        self.worm_shaft.rotate(90, [1, 0, 0]).translate([0, -35, 0])
        for bearing, side in zip(self.worm_bearings, (1, -1)):
            bearing.rotate(90, [1, 0, 0]).translate(
                [0, side * (DEPTH + 0.2 + p.BEARING_WIDTH / 2), 0])
        for axle, side in zip(self.axles, (-1, 1)):
            axle.translate([side * p.DISTANCE, 0, 0])
        self.pump.translate([0, p.PUMP_AT, 0])
        self.handle.translate([0, HANDLE_AT, 0])
        self.cross_pin.translate([0, PIN_AT, 0])
        for side, crank, arms, height in (
                (-1, self.left_crank, self.left_arms, p.INNER_RODS),
                (1, self.right_crank, self.right_arms, p.OUTER_RODS)):
            crank.translate([side * CRANK_AT, 0, 0])
            for arm, z in zip(arms, (height, -height - p.ROD_THICKNESS)):
                arm.translate([side * CRANK_AT, 0, z])
