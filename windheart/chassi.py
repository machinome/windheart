from solid2 import (difference, translate, union, rotate,
                    cylinder, cube)
from solid_framework.wrapped_scad import sin
from solid_framework.piece import Piece
import parameters as p


class Chassi(Piece):

    def __init__(self):
        self.distance = (p.modul * p.central_teeth / 2 +
                         p.modul * p.threads / (2 * sin(p.central_helix_angle))
                         )
        self.gear_radius = p.central_teeth * p.modul / 2
        self.clearance = p.modul / 2
        super().__init__()

    def gear_belt(self):
      t = p.case_thickness
      c = self.clearance

      # set clearance on all variables
      d = self.distance + c
      r = self.gear_radius + c;
      h = p.central_gear_height - 2 * c;

      depth = p.worm_length / 2 + p.worm_holder_length + 2 * c

      return(
          translate([0, 0, -p.central_gear_height / 2 + c])(
              difference()(
                  # Add case_thickness to make the case
                  union()(
                      translate([-d - t, 0, 0])(
                          cylinder(r=r + t, h=h)
                      ),
                      translate([d + t, 0, 0])(
                          cylinder(r=r + t, h=h)
                      ),
                      translate([-d - t, -depth, 0])(
                          cube([2 * (d + t), 2 * depth, h])
                      ),
                  ),
                  # Now without case_thickness. +2 and -1 is for
                  # extrapolating holes for better preview
                  translate([-d, 0, -1])(
                      cylinder(r=r, h=h + 2)
                  ),
                  translate([d, 0, -1])(
                      cylinder(r=r, h=h + 2)
                  ),
                  translate([-d, -depth + t , -1])(
                      cube([2 * d, 2 * depth - 2 * t, h + 2])
                  ),
              )
          )
      )

    def bearing_holder(self):
        return (
            difference()(
                cylinder(r=p.bearing_radius + p.case_thickness + p.tolerance,
                        h=p.bearing_height + p.case_thickness + p.tolerance),

                cylinder(r=p.bearing_radius - p.case_thickness,
                         h=p.bearing_height + p.case_thickness + p.tolerance + 1),
                cylinder(r=p.bearing_radius,
                         h=p.bearing_height + p.tolerance),
            )
        )

    def bearing_holders(self):
        depth = p.worm_length / 2 + 3 * p.case_thickness + 2 * self.clearance
        holder = translate([0, depth, 0])(
            rotate(-90, [1, 0, 0])(
                self.bearing_holder()
            )
        )
        return holder + rotate(180, [1, 0, 0])(holder)


    def shape(self):
        case = self.gear_belt() + self.bearing_holders()

        rod = translate(
            [0, self.gear_radius + p.case_thickness + self.clearance + 1]
        )(
            rotate(90, [1, 0, 0])(
                cylinder(r=p.rod_diameter / 2 + self.clearance,
                         h=(self.gear_radius + p.case_thickness + self.clearance) * 2 + 2)
            )
        )

        return case - rod
