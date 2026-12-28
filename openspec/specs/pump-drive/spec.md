# pump-drive Specification

## Purpose
How the turning of the two reels reaches the pump through the cranks and rods.
## Requirements
### Requirement: The four rods work one pump
Two connecting rods on each reel SHALL join their crank to one cross pin at the
pump's handle, and keep their length of 400 mm at every angle.

#### Scenario: A whole turn of the reels
- **WHEN** the reels turn once
- **THEN** the far end of every rod stays on the pump's axis, at the cross pin

### Requirement: The pump makes one stroke for each turn of the reels
The handle SHALL go out and back once for each turn of the reels, never less
than 10 mm from the closed end nor past the 121 mm the pump allows.

#### Scenario: The ends of the stroke
- **WHEN** the reels turn once
- **THEN** the handle's least travel is 10 mm and its greatest is below 121 mm

### Requirement: Nothing collides
No part SHALL cut another during a turn, apart from the meshing gears' allowance.

#### Scenario: Through a turn
- **WHEN** the reels stand at each of twelve positions of a turn
- **THEN** no two parts other than gears in mesh share more than 0.05 mm³

