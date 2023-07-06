from solid2 import cylinder
from solid_framework.node import Node
from windheart import Engine, Pump, Chassi
import parameters as p


class Windmill(Node):

    def render(self):

        engine = Engine()
        pump = Pump()

        pump.rotate(-90)
        pump.translate([0, p.pump_distance, 0])

        course = engine.get_course()
        pump.set_course(course + p.pump_initial_course)

        chassi = Chassi()

        return [
            engine,
            pump,
            #chassi,
        ]
