from solid_framework.assemble import Assemble
from windheart.pump.body import PumpBody
from windheart.pump.handle import PumpHandle
from windheart.pump import parameters as p


class Pump(Assemble):

    def __init__(self):
        self.body = PumpBody()
        self.handle = PumpHandle()
        self.handle.translate([0, 0, p.body_length + 2 * p.end_length])
        super().__init__()

    def set_course(self, course):
        course = course
        self.handle.translate([0, 0, course])

    def assemble(self, t):
        return [
            self.body,
            self.handle
        ]
