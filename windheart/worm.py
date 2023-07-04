from math import pi
from solid_framework.wrapped_scad import cos, ceil
from solid2 import translate, rotate, union, difference, cylinder
import parameters as p
from scad_dependencies import Getriebe
from solid_framework.piece import Piece

teeth_space = p.modul * pi / cos(p.central_helix_angle);
parity_modifier = 1 if int(p.threads) % 2 else 0.5

class Worm(Piece):
    """The worm gear, connected to the helixes to drive the whole engine"""

    axis = [0, 1, 0]

    def shape(self):
        return union()(
            translate([0, (ceil(p.worm_length / (2 * teeth_space)) - parity_modifier) * teeth_space, 0])(
                rotate([90, 180 / p.threads, 0])(
                    Getriebe.schnecke(p.modul, p.threads, p.worm_length, p.rod_diameter, p.central_pressure_angle, p.central_helix_angle),
                )
            ),

            translate([0, p.worm_length / 2 + 10 - 1, 0])(
                rotate(90, [1, 0, 0])(
                    difference()(
                        cylinder(r=p.rod_diameter + p.case_thickness, h=p.worm_holder_length),
                        translate([0, 0, -1])(
                            cylinder(r=p.rod_diameter / 2, h=45)
                        ),
                    )
                )
            )
        )
