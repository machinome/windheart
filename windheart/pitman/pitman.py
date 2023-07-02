from solid_framework.assemble import Assemble
from windheart.pitman.arm import PitmanArm
from windheart.pitman.holder import PitmanHolder

class Pitman(Assemble):

    axis = [0, 0, 1]

    def assemble(self, t):
        return [
            PitmanHolder(),
            PitmanArm(),
        ]
