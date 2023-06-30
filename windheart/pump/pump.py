from core.assemble import Assemble
from windheart.pump.body import PumpBody
from windheart.pump.handle import PumpHandle

class Pump(Assemble):
    def assemble(self):
        self.body = PumpBody()
        self.handle = PumpHandle()

        self.attach(self.body)
        self.attach(self.handle)
