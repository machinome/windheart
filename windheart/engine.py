from core.assemble import Assemble
from windheart.worm import Worm
from windheart.gear_reel import GearReel
from windheart.pump import Pump
import parameters as p


class Engine(Assemble):

    def assemble(self):
        self.worm = Worm()

        self.l_reel = GearReel(0,
                               0,
                               p.peripheral_helix_angle)

        self.r_reel = GearReel(-180 / p.central_teeth + 180,
                               -180 / p.peripheral_teeth,
                               -p.peripheral_helix_angle)

        self.l_reel.translate([-self.l_reel.radius, 0, 0])
        self.r_reel.translate([self.r_reel.radius, 0, 0])

        self.pump = Pump()

        self.pump.rotate(-90, [1, 0, 0])
        self.pump.translate([0, 100, 0])

        self.attach(self.worm)
        self.attach(self.l_reel)
        self.attach(self.r_reel)

        self.attach(self.pump)

    def animate(self, t):
        rotation = t * 360
        self.worm.axis = [0, 1, 0]
        self.worm.rotate(-rotation * p.central_teeth / p.threads)
        self.l_reel.rotate(rotation)
        self.r_reel.rotate(-rotation)
