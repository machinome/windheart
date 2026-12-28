"""The connecting rods, and the round stock and bearings they turn on."""
from solid2 import cube, cylinder

from machinome.material import Color
from machinome.node.solid2 import Solid2Node
from machinome.parameters import Length

from . import parameters as p


class Rod(Solid2Node):
    """Carries a crank's turning to the pump. A bearing sits in each end."""

    color = Color('#e8e4da')

    def render(self):
        body = cube([20, p.ROD_LENGTH, p.ROD_THICKNESS]).translate([-10, 0, 0])
        for y in 0, p.ROD_LENGTH:
            body += cylinder(r=13, h=p.ROD_THICKNESS, _fn=96).translate([0, y, 0])
        for y in 0, p.ROD_LENGTH:
            body -= cylinder(r=6, h=40, center=True, _fn=64).translate([0, y, 0])
            seat = cylinder(d=p.BEARING_DIAMETER + 2 * p.FIT, h=p.BEARING_WIDTH, _fn=96)
            body -= seat.translate([0, y, (p.ROD_THICKNESS - p.BEARING_WIDTH) / 2])
        return body


class Bearing(Solid2Node):
    """A 608 bearing, drawn as one ring, along Z from its middle."""

    color = Color('#9aa0a6')

    def render(self):
        width = p.BEARING_WIDTH - 2 * p.FIT
        return (cylinder(d=p.BEARING_DIAMETER, h=width, center=True, _fn=96)
                - cylinder(d=p.SHAFT + 2 * p.FIT, h=20, center=True, _fn=48))


class Shaft(Solid2Node):
    """Round steel of 8 mm, along Z from its middle."""

    length = Length(100, min=0)
    color = Color('#7d838a')

    def render(self):
        return cylinder(d=p.SHAFT, h=self.length, center=True, _fn=48)
