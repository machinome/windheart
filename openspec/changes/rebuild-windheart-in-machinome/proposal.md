## Why

Luis Fagundes designed Windheart in July 2022: a windmill gearbox that drives
an air pump. The work on it in 2023 became Machinome. The machine itself was
never finished: its gears came from a library whose licence forbids commercial
use, half of its moving parts were switched off in the last complete version
(`6798f15`), and no later version has the rods or the pump. The demonstration
of Machinome for GIG needs this machine, whole and working, beside the code
that makes it.

## What Changes

- The 2022-2023 design is rebuilt in Machinome from its own parameters: worm,
  two gear reels, four connecting rods, pump and case.
- Every gear comes from BOSL2 (BSD-2-Clause), which solid2 carries.
- What the old version left open is settled and written down: how the four
  rods share one pin at the pump, and the size of the case round the new gears.
- The old sources and the early copy of the framework leave the working tree.
  They stay in the history, whose commits are not rewritten.
- The new work is under CERN-OHL-S-2.0+. Earlier revisions
  keep GPLv3 for whoever received them.

## Capabilities

### New Capabilities

- `gear-train`: the worm, the two reels it turns in opposite senses, and their
  herringbone gears in mesh.
- `pump-drive`: the cranks, the four connecting rods and the pump's stroke.
- `machine-operation`: what turns the machine, and the views that explain it.

### Modified Capabilities

None.

## Impact

`windheart/` is replaced, `solid_framework/`, `parameters.py` and
`scad_dependencies.py` are removed, and `pyproject.toml`, `README.md`, `NOTICE`,
`CREDITS` and `LICENSE` are written. The model needs the
development version of Machinome, not 0.9.0.

Out of scope: sails and tower, which were never drawn; the inside of the pump;
the bolts of the connecting rods; an app of its own, since the viewer's
controls are enough.
