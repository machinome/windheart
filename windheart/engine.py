from core.assemble import Assemble
from windheart.worm import Worm
from windheart.gear_reel import GearReel


class Engine(Assemble):

    def assemble(self):
        worm = Worm()

        l_reel = GearReel()
        l_reel.translate([-l_reel.radius, 0, 0])

        self.attach(worm)
        self.attach(l_reel)
