from math import pi, ceil
from math_degree import cos
from solid2 import translate, rotate, union, difference, cylinder
import parameters as p
from scad_dependencies import Getriebe
from core.piece import Piece

teeth_space = p.modul * pi / cos(p.central_helix_angle);
parity_modifier = 1 if int(p.threads) % 2 else 0.5

class Worm(Piece):
    """The worm gear, connected to the helixes to drive the whole engine"""
    dev = False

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

    def rotated(self, rotation):
        return rotate(
            -rotation * p.central_teeth / p.threads,
            [0, 1, 0],
        )(self.model)
