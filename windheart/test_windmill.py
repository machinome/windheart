from itertools import combinations

from machinome.simulation import Sim
from machinome.test import TestCase, testing_steps

from windheart import parameters as p
from windheart.windmill import Windheart

A_TURN = 40 / 3                 # seconds for a turn of the reels, one turn of the worm a second
ALLOWED = 0.05                  # mm³, in the gears' mesh
TWELVE = testing_steps(12, end=A_TURN * 11 / 12)


def solids(node, name=''):
    """Every part with its path, the assemblies opened."""
    children = getattr(node, 'children', None) or []
    if not children:
        return [(name, node)]
    return [found for child in children for found in solids(child, f'{name}/{child.name}')]


class WindheartTest(TestCase):
    node = Windheart

    def test_each_reel_is_one_part(self):
        for reel in self.node.left, self.node.right:
            self.assertNoDisconnectedSolids(reel)

    @testing_steps(5, end=0.3)
    def test_the_gears_mesh_through_a_tooth(self):
        m = self.node
        for a, b in (m.worm, m.left), (m.worm, m.right), (m.left, m.right):
            self.assertIntersectVolumeBelow(a, b, ALLOWED)

    def test_half_a_tooth_out_they_cut(self):
        m = self.node
        self.assertBlockedBeyond(m.left, 4.5, m.worm, volume_epsilon=1)
        self.assertBlockedBeyond(m.right, 3, m.left, volume_epsilon=1)

    @TWELVE
    def test_nothing_else_touches(self):
        gears = {self.node.worm, self.node.left, self.node.right}
        parts = [(n, s, s.mesh.bounds) for n, s in solids(self.node)]
        for (n, a, ab), (o, b, bb) in combinations(parts, 2):
            if {a, b} <= gears or (ab[1] < bb[0]).any() or (bb[1] < ab[0]).any():
                continue
            with self.subTest(f'{n} {o}'):
                self.assertIntersectVolumeBelow(a, b, ALLOWED)

    @TWELVE
    def test_the_rods_hold_the_cross_pin(self):
        m = self.node
        pin = m.cross_pin.mesh.bounds.mean(axis=0)
        self.assertAlmostEqual(pin[0], 0, delta=0.01)
        for arm in [*m.left_arms, *m.right_arms]:
            far = arm.bearings[1].mesh.bounds.mean(axis=0)
            self.assertAlmostEqual(far[0], pin[0], delta=0.01)
            self.assertAlmostEqual(far[1], pin[1], delta=0.01)


class RunTest(TestCase):
    node = Windheart

    def test_forty_turns_of_the_worm(self):
        sim = Sim(Windheart())
        sim.run(40)
        m = sim.node
        self.assertAlmostEqual(m.worm.turn.value, 40 * 360, places=3)
        self.assertAlmostEqual(m.right.turn.value, 3 * 360, places=3)
        self.assertAlmostEqual(m.left.turn.value, -3 * 360, places=3)

    def test_the_stroke(self):
        sim, seen = Sim(Windheart()), []
        for _ in range(160):
            sim.run(A_TURN / 160)
            seen.append(sim.node.handle.travel.value)
        self.assertAlmostEqual(min(seen), p.LEAST_TRAVEL, delta=0.05)
        self.assertLess(max(seen), p.PUMP_TRAVEL)
        self.assertGreater(max(seen), 90)

    def test_no_wind_no_motion(self):
        sim = Sim(Windheart())
        sim.run(1)
        sim.signal('wind', to=0, duration=0)
        sim.run(0)
        before = sim.node.worm.turn.value
        sim.run(5)
        self.assertEqual(sim.node.worm.turn.value, before)
