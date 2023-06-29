from core.assemble import Assemble
from windheart.worm import Worm
from windheart.gear_reel import GearReel
import parameters as p


class Engine(Assemble):

    def assemble(self):
        worm = Worm()

        rotation = 0
        l_reel = GearReel(rotation,
                          rotation,
                          p.peripheral_helix_angle)

        r_reel = GearReel(-rotation - 180 / p.central_teeth + 180,
                          -rotation - 180 / p.peripheral_teeth,
                          -p.peripheral_helix_angle)

        l_reel.translate([-l_reel.radius, 0, 0])
        r_reel.translate([r_reel.radius, 0, 0])

        self.attach(worm)
        self.attach(l_reel)
        self.attach(r_reel)
