from core.assemble import Assemble
from windheart.pump.body import PumpBody
from windheart.pump.handle import PumpHandle

class Pump(Assemble):

    def assemble(self, t):
        return [
            PumpBody(),
            PumpHandle(),
        ]
