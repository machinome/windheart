from solid_framework.node import Node
from windheart.pitman.arm import PitmanArm
from windheart.pitman.holder import PitmanHolder

class Pitman(Node):

    axis = [0, 0, 1]

    def render(self, t):
        return [
            PitmanHolder(),
            PitmanArm(),
        ]
