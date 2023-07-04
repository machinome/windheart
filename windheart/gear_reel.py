from math import pi
from solid_framework.wrapped_scad import sin, cos
from solid2 import (translate, rotate, union, difference, cylinder,
                    rotate_extrude, circle, square)
from scad_dependencies import Getriebe
import parameters as p
from solid_framework.piece import Piece


class GearReel(Piece):

    axis = [0, 0, 1]

    def __init__(self,
                 central_angle=0,
                 peripheral_angle=0,
                 peripheral_teeth_angle=p.peripheral_helix_angle,
                 ):
        """
        * central_angle: Z axis rotation of central gear, synchronized with worm depending on reel side
        * peripheral_angle: Z axis rotation of peripheral gears, synchronized with opposite peripheral gear
        * peripheral_teeth_angle: the angle of the teeth of peripheral gear, to fit into the opposite gear teeth
        """

        self.radius = (p.modul * p.central_teeth / 2 +
                       (p.modul * p.threads / (2 * sin(p.central_helix_angle)))
                       )

        self.central_angle = central_angle
        self.peripheral_angle = peripheral_angle
        self.peripheral_teeth_angle = peripheral_teeth_angle
        self.peripheral_modul = 2 * self.radius / p.peripheral_teeth;

        super().__init__(central_angle, peripheral_angle, peripheral_teeth_angle)

    def central_gear(self):
        """The central gear in each gear reel, driven by to the worm"""
        teeth = p.central_teeth
        height = p.central_gear_height
        gear_angle = p.central_gear_angle
        helix_angle = p.central_helix_angle
        # Pitch cone radius
        radius_gear = p.modul * teeth / 2;
        radius_worm = p.modul * p.threads / (2 * sin(p.central_helix_angle));
        # base rotation of the gear
        gamma = -90 * height * sin(helix_angle) / (pi * radius_gear);

        return (
            translate([0, 0, -height / 2])(
                rotate([0, 0, gamma + self.central_angle])(
                    Getriebe.stirnrad(p.modul, teeth, height, 0, gear_angle, -helix_angle, False)
                )
            )
        )

    def peripheral_gear(self, helix_angle):
        """Two peripheral gears will be connected on each side of the central gear,
        spinning in same angular speed of it, in a single piece shaped as a a reel.
        Each peripheral gear is connected to the peripheral gear of the opposite reel,
        driving and being driven by it, while driving a pitman arm."""
        return Getriebe.pfeilrad(
            modul=self.peripheral_modul,
            zahnzahl=p.peripheral_teeth,
            breite=p.peripheral_gear_height,
            bohrung=0,
            eingriffswinkel=p.peripheral_pressure_angle,
            schraegungswinkel=helix_angle,
            optimiert=False)

    def half_reel(self):
        """This is the body that meshes the central gear to one peripheral gear"""
        gap = p.modul * (p.threads / (2 * sin(p.central_helix_angle)))
        width = self.peripheral_modul * p.peripheral_teeth / 2
        return (
            translate([0, 0, -p.vertical_distance])(
                rotate_extrude(angle=360, convexity=10)(
                    difference()(
                        square([width,
                                p.vertical_distance - p.central_gear_height / 2]),
                        translate([width, gap, 0])(
                            circle(gap)
                        ),
                    )
                )
            )
        )


    def shape(self):
        """A single piece, containing one central gear, two peripheral gears and two half reels.
        It's driven by the worm and drives two pitman arms, synchronized with the opposite reel.
        """
        y_shift = 0
        if self.peripheral_teeth_angle > 0:
            y_shift = -p.rod_diameter / 2

        return (
            difference()(
                union()(
                    self.central_gear(),

                    translate([0, 0, p.vertical_distance])(
                        rotate(self.peripheral_angle, [0, 0, 1])(
                            self.peripheral_gear(self.peripheral_teeth_angle)
                        )
                    ),

                    translate([0, 0, -p.vertical_distance - p.peripheral_gear_height])(
                        rotate(self.peripheral_angle, [0, 0, 1])(
                            self.peripheral_gear(-self.peripheral_teeth_angle)
                        )
                    ),

                    self.half_reel(),
                    rotate(180, [0, 1, 0])(
                        self.half_reel(),
                    ),
                ),

                translate([p.pitman_radius * cos(self.central_angle),
                           p.pitman_radius * sin(self.central_angle) + y_shift,
                           -p.vertical_distance - p.peripheral_gear_height - 20])(
                               cylinder(r=p.rod_diameter/2,
                                        h=2 * p.vertical_distance + 2 * p.peripheral_gear_height + 40)
                           ),
            )
        )
