from solid2 import translate, cylinder, union, rotate
from solid_framework.node import Node
from windheart.pump import parameters as p


class PumpHandle(Node):

    def render(self):
        return union()(
            # pump rod
            translate([0, 0, -p.max_course])(
                cylinder(r=p.pump_diameter / 2,
                         h=p.max_course),
            ),

            # handle
            translate([0, 0, 0])(
                cylinder(r=p.handle_diameter / 2,
                         h=p.handle_length),
                translate([0, p.handle_width / 2, p.handle_length])(
                    rotate(90, [1, 0, 0])(
                        cylinder(r=p.handle_diameter / 2,
                                 h=p.handle_length),
                    )
                ),
            ),
        )
