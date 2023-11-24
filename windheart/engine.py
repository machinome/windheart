from solid_node.node import AssemblyNode, OpenScadNode
from solid_node.test import TestCaseMixin, testing_steps
from .worm import Worm
from .central_gear import CentralGear

TEETH = 30

class Engine(AssemblyNode, TestCaseMixin):

    worm = Worm(
            length=50,
            diameter=60,
            starts=3, 
            mod=3.0, 
    )
    
    

    left_gear = CentralGear(worm, TEETH, name='left_gear')
    right_gear = CentralGear(worm, TEETH, name='right_gear')

    def render(self):
        self.worm.rotate(90, [1, 0, 0])

        gear_radius = self.right_gear.as_number(self.right_gear.pitch_radius)

        rotation = 360 * self.time

        self.worm.rotate(
            -rotation * self.left_gear.teeth / self.worm.starts,
            [0, 1, 0], 
        )

        holder = OpenScadNode('holder.scad')

        self.left_gear.rotate(-rotation, [0, 0, 1])

        self.left_gear.translate([gear_radius, 0, 0])
        self.left_gear.translate([self.worm.diameter/2, 0, 0])
        self.left_gear.translate([1.6, 0, 0])

        self.right_gear.rotate(rotation, [0, 0, 1])
        self.right_gear.rotate(-180 / self.right_gear.teeth, [0, 0, 1])

        self.right_gear.translate([-gear_radius, 0, 0])
        self.right_gear.translate([-self.worm.diameter/2, 0, 0])
        self.right_gear.translate([-1.6, 0, 0])

        return [
                self.worm,
                self.left_gear,
                self.right_gear,
                #holder,
        ]

    @testing_steps(3, end=1 / 2 * TEETH)
    def test_worm_and_left_gear_do_not_intersect(self):
        self.assertNotIntersecting(self.worm, self.left_gear)

    def test_worm_and_left_gear_intersect_if_gear_rotates_half_step(self):
        self.left_gear.rotate(180 / TEETH, [0, 0, 1])
        self.assertIntersecting(self.worm, self.left_gear)

    def test_worm_and_right_gear_do_not_intersect(self):
        self.assertNotIntersecting(self.worm, self.right_gear)
