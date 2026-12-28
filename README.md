# Windheart

A windmill gearbox that drives an air pump. The wind turns a worm, the worm
turns two reels in opposite senses, and four connecting rods carry their
turning to the pump. Luis Fagundes designed it in July 2022, and the work on
it became [Machinome](https://github.com/machinome/machinome).

`windheart/windmill.py` is the machine: its parts and what drives what. The
gears are in `gears.py`, the rods in `rods.py`, the pump in `pump.py`, the case
in `case.py` and every number in `parameters.py`.

With the development version of Machinome, at commit `c607321f`, and OpenSCAD:

    machinome develop windmill
    machinome test windmill --mesh

The first run draws every part and takes some minutes.

The sails and the tower were never drawn, and the pump is drawn from its
outside.

Licensed under CERN-OHL-S-2.0+. See [LICENSE](LICENSE),
[NOTICE](NOTICE) and [CREDITS](CREDITS).
