from solid_node.node import AssemblyNode
from solid_node.exceptions import MeshNotRendered
from .worm import Worm
from .central_gear import CentralGear

class Engine(AssemblyNode):

    def render(self):
        worm = Worm(
            length=50,
            diameter=60,
            starts=3,
            mod=3.0,
        )
        worm.rotate(90, [1, 0, 0])

        gear = CentralGear(worm, 30)

        rotation = 360 * self.time
        worm.rotate(
            -rotation * gear.teeth / worm.starts,
            [0, 1, 0],
        )
        gear.rotate(-rotation, [0, 0, 1])


        gear.translate([gear.pitch_radius, 0, 0])
        gear.translate([worm.diameter/2, 0, 0])

        return [
            gear,
            worm,
        ]
