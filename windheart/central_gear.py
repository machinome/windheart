from solid_node.node import Solid2Node
from solid2.extensions.bosl2 import gears
from solid2 import cylinder

class CentralGear(Solid2Node):

    def __init__(self, worm, teeth, **kwargs):
        self.teeth = teeth
        self.worm = worm

        super().__init__(teeth, worm.mod, worm.pressure_angle,
                         worm.diameter, worm.starts, worm.pitch, **kwargs)

    def render(self):
        return gears.worm_gear(
            teeth=self.teeth,
            pitch=self.worm.pitch,
            mod=self.worm.mod,
            pressure_angle=self.worm.pressure_angle,
            worm_diam=self.worm.diameter,
            worm_starts=self.worm.starts,
        )

    @property
    def pitch_radius(self):
        return gears.pitch_radius(
            teeth=self.teeth,
            mod=self.worm.mod,
        )
