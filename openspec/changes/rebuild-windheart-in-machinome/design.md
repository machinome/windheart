## Context

The source is commit `6798f15` of this repository: `parameters.py` and the
modules of `windheart/`. In it the right-hand reel and rods, and the case, are
switched off. The last commits hold only a worm and two gears, tried with BOSL2.

## Coordinates

The worm lies along Y, the wind side at -Y. The reels stand along Z at
X = ∓D. The pump lies along Y at X = 0, its handle outward. Millimetres and
degrees. The reels' angle 0 has both cranks toward the worm.

## Goals / Non-Goals

Goal: the design as it was drawn, working, in code short enough to read on a
page. Not a goal: a windmill ready to build.

## Decisions

1. **BOSL2's own worm and worm gear.** The old numbers fit its formulas
   exactly: module 3, 3 starts and a lead angle of 10° give the old worm
   diameter, 51.83.
2. **The gears stand 1.6 mm further apart than theory.** BOSL2's pair cuts
   itself by about 20 mm³ at the theoretical distance, at every angle. Luis
   added 1.6 mm in July 2023 (`7d49e22`); with a crowning of 0.6 it leaves
   0.003 mm³, measured. Alternative: more backlash, which did not cure it.
3. **The herringbone gears take their module from the distance**, as in 2022,
   so that 60 teeth meet 60 teeth in the middle.
4. **The right-hand rods run outside the left-hand ones.** All four met in one
   place at the pump. One pair is moved out by a rod's thickness and 1 mm.
5. **One 8 mm cross pin goes through the pump's handle.** Nothing joined the
   rods to it before.
6. **The case takes the size of the new gears.** They are 28 mm thick, not 42,
   and their rim is wider. Its form is unchanged.
7. **The pump sits where its handle is 10 mm out at the shortest stroke**, the
   old `pump_initial_course`, and not at the old fixed 120 mm.
8. **Hubs clear the worm.** The hollow of each hub follows the worm's outside
   with 1.5 mm to spare.

## Risks / Trade-offs

Meshes, not exact shapes: BOSL2 draws in OpenSCAD. The allowance of 0.05 mm³
is stated in the spec for that reason.
