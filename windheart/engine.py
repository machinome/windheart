from solid2 import cylinder
from solid_framework.wrapped_scad import cos, sin, asin
from solid_framework.assemble import Assemble
from windheart import Worm, GearReel, PitmanHolder, PitmanArm
import parameters as p


def get_rotation(t):
    return t * 360


def pitman_position(rotation):
    reel_radius = GearReel().radius
    x = p.pitman_radius * cos(rotation) - reel_radius
    y = p.pitman_radius * sin(rotation)

    z = p.vertical_distance + p.peripheral_gear_height + p.pitman_distance
    angle = asin(x / p.pitman_length)

    return x, y, z, angle


class Engine(Assemble):

    def get_course(self, t):
        """The straight linear course at the end of the pitman arm
        course is 0 on θ = 270
        course is max on θ = 90
        """
        rotation = get_rotation(t)
        _, bottom_y, _, bottom_angle = pitman_position(270)
        _, y, _, angle = pitman_position(rotation)

        bottom = bottom_y + p.pitman_length * cos(bottom_angle)
        current = y + p.pitman_length * cos(angle)

        return current - bottom

    def assemble(self, t):

        worm = Worm()

        l_reel = GearReel(0,
                          0,
                          p.peripheral_helix_angle)

        r_reel = GearReel(-180 / p.central_teeth + 180,
                          -180 / p.peripheral_teeth,
                          -p.peripheral_helix_angle)

        # Now the pitman arms: top-left, top-right, bottom-left, bottom-right
        tl_pitman = PitmanArm()
        tr_pitman = PitmanArm()
        bl_pitman = PitmanArm()
        br_pitman = PitmanArm()

        l_holder = PitmanHolder()
        r_holder = PitmanHolder()

        rotation = get_rotation(t)

        reel_radius = l_reel.radius

        # Pitman transformations
        x, y, z, angle = pitman_position(rotation)

        # All rotations
        worm.rotate(-rotation * p.central_teeth / p.threads)
        l_reel.rotate(rotation)
        r_reel.rotate(-rotation)
        tl_pitman.rotate(angle)
        bl_pitman.rotate(angle)
        tr_pitman.rotate(-angle)
        br_pitman.rotate(-angle)

        # All translations
        l_reel.translate([-reel_radius, 0, 0])
        r_reel.translate([reel_radius, 0, 0])

        # Pitman
        x = p.pitman_radius * cos(rotation) - reel_radius

        tl_pitman.translate([x, y, +z])
        bl_pitman.translate([x, y, -z])
        tr_pitman.translate([-x, y, +z])
        br_pitman.translate([-x, y, -z])

        l_holder.translate([x, y, -z])
        r_holder.translate([-x, y, -z])

        left = [
            l_reel,
            tl_pitman,
            bl_pitman,
            l_holder,
        ]
        right = [
            r_reel,
            tr_pitman,
            br_pitman,
            r_holder,
        ]

        return [ worm ] + left + right
