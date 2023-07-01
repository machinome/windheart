from solid2 import cylinder
from core.wrapped_scad import cos, sin, asin
from core.assemble import Assemble
from windheart import Worm, GearReel, PitmanHolder, PitmanArm
import parameters as p


class Engine(Assemble):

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

        rotation = t * 360

        reel_radius = l_reel.radius

        # Pitman transformations
        x = p.pitman_radius * cos(rotation) - reel_radius
        y = p.pitman_radius * sin(rotation)
        z = p.vertical_distance + p.peripheral_gear_height + p.pitman_distance
        angle = asin(x / p.pitman_length)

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

        return [
            worm,
            l_reel,
            r_reel,
            tl_pitman,
            bl_pitman,
            tr_pitman,
            br_pitman,
            l_holder,
            r_holder,
        ]
