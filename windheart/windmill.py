from solid2 import cylinder
from solid_framework.assemble import Assemble
from windheart import Engine, Pump, Chassi
import parameters as p


class Windmill(Assemble):

    def assemble(self, t):

        engine = Engine()
        pump = Pump()

        pump.rotate(-90)
        pump.translate([0, p.pump_distance, 0])

        course = engine.get_course(t)
        pump.set_course(course + p.pump_initial_course)

        chassi = Chassi()

        return [
            engine,
            pump,
            chassi,
        ]
