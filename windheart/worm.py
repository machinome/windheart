from solid_node.node import Solid2Node
from solid2.extensions.bosl2 import gears


class Worm(Solid2Node):
    def __init__(self, length, diameter, starts, mod, pressure_angle=20, pitch=5):
        self.length = length
        self.diameter = diameter
        self.starts = starts
        self.mod = mod
        self.pressure_angle = pressure_angle
        self.pitch = pitch

        super().__init__(length, diameter, starts, mod, pressure_angle, pitch)

    def render(self):

        return gears.worm(
            pitch=self.pitch,
            d=self.diameter,
            starts=self.starts,
            mod=self.mod,
            l=self.length,
            pressure_angle=self.pressure_angle,
        )
