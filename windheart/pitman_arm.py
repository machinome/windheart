from solid2 import (import_scad,
                   translate, rotate,
                   union, difference,
                   cube, cylinder)
from parameters import pitman_length as length
from solid_framework.piece import Piece

ISOThread = import_scad('ISOThread.scad')

class PitmanArm(Piece):

    axis = [0, 0, 1]

    def shape(self):
        shape = union()(
            self.pitman_left(),
            self.pitman_right(),
        )
        return translate([0, length, 0])(shape)

    def half_pitman_arm(self):
        return (
            rotate(180, [0, 0, 1])(
                difference()(
                    union()(
                        cylinder(h=6.5, r=13.12345),
                        translate([-10, 0, 0])(
                            cube([20, length, 6.5])
                        ),
                        translate([0, length, 0])(
                            cylinder(h=6.5, r=13)
                        )
                    ),
                    translate([0, 0, 3])(
                        cylinder(r=11, h=17)
                    ),
                    translate([0, length, 3])(
                        cylinder(r=11, h=7)
                    ),
                    cylinder(h=7, r=6),
                    translate([0, length, 0])(
                        cylinder(h=7, r=6)
                    ),
                )
            )
        )

    def pitman_left(self):
        return (
            difference()(
                self.half_pitman_arm(),
                translate([0, -20, 0])(
                    self.bolt_with_nut()
                ),
                translate([0, -length / 2, 0])(
                    self.rotated_bolt_with_nut()
                ),
                translate([0, -length + 20, 0])(
                    self.bolt_with_nut()
                ),
            )
        )

    def pitman_right(self):
        return (
            translate([0, 0, 13])(
                rotate(180, [0, 1, 0])(
                    difference()(
                        self.half_pitman_arm(),
                        translate([0, -20, 0])(
                            self.rotated_bolt_with_nut()
                        ),
                        translate([0, -length / 2, 0])(
                            self.bolt_with_nut()
                        ),
                        translate([0, -length + 20, 0])(
                            self.rotated_bolt_with_nut()
                        ),
                    )
                )
            )
        )

    def bolt_with_nut(self):
        ISOThread.hex_nut(3);
        return union()(
            cylinder(r=1.7, h=13),
            translate([0, 0, 9.5])(
                cylinder(r=3.7, h=.5),
            ),
            translate([0, 0, 10])(
                cylinder(r=3, h=3)
            ),
        )

    def rotated_bolt_with_nut(self):
        return (
            translate([0, 0, 13])(
                rotate(180, [1, 0, 0])(
                    self.bolt_with_nut()
                )
            )
        )
