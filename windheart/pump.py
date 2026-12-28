"""A bought hand pump, drawn from its outside. It lies along Y."""
from solid2 import cylinder

from machinome.material import Color
from machinome.motion.joints import Prismatic
from machinome.node.solid2 import Solid2Node

from . import parameters as p


class PumpBody(Solid2Node):
    color = Color('#33383c')

    def render(self):
        body = cylinder(d=24.5, h=p.PUMP_LENGTH, _fn=96)
        body += cylinder(d=29.5, h=9.5, _fn=96)
        body += cylinder(d=29.5, h=9.5, _fn=96).translate([0, 0, p.PUMP_LENGTH - 9.5])
        body += cylinder(d=16, h=10, _fn=64).translate([0, 0, -9])
        body -= cylinder(d=10.4, h=p.PUMP_LENGTH, _fn=64).translate([0, 0, 15])
        return body.rotate([-90, 0, 0])


class PumpHandle(Solid2Node):
    """The plunger and its handle. The cross pin of the rods goes through it."""

    color = Color('#d94e32')
    travel = Prismatic(axis=(0, 1, 0))

    def render(self):
        bar = cylinder(d=15, h=p.HANDLE_LENGTH, center=True, _fn=64)
        bar = bar.rotate([90, 0, 0]).translate([0, 0, p.HANDLE_LENGTH])
        pin = cylinder(d=p.SHAFT + 2 * p.FIT, h=100, center=True, _fn=48)
        pin = pin.rotate([90, 0, 0]).translate([0, 0, p.HANDLE_LENGTH])
        plunger = cylinder(d=10, h=p.PUMP_TRAVEL + 1, _fn=64).translate([0, 0, -p.PUMP_TRAVEL])
        stem = cylinder(d=15, h=p.HANDLE_LENGTH, _fn=64)
        return (plunger + stem + bar - pin).rotate([-90, 0, 0])
