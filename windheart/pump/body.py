from solid2 import translate, cylinder, union
from solid_framework.piece import Piece
from windheart.pump import parameters as p

class PumpBody(Piece):

    def shape(self):
        return union()(
            # body
            translate([0, 0, p.end_length])(
                cylinder(r=p.body_diameter / 2,
                         h=p.body_length),
            ),
            cylinder(r=p.end_diameter / 2,
                     h=p.end_length),
            translate([0, 0, p.body_length + p.end_length])(
                cylinder(r=p.end_diameter / 2,
                         h=p.end_length),
            ),

            # Tip
            translate([0, 0, -p.tip_length])(
                cylinder(r=p.tip_diameter / 2,
                         h=p.tip_length),
            ),

        )
