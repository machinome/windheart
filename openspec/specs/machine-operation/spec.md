# machine-operation Specification

## Purpose
What turns the machine, and how its works are seen.
## Requirements
### Requirement: The wind turns the machine
The machine SHALL turn by itself at the speed its `wind` control sets, and
stand still when it is 0.

#### Scenario: Wind at its default
- **WHEN** the machine is opened and time passes
- **THEN** the worm turns, the reels follow and the pump works

#### Scenario: No wind
- **WHEN** `wind` is 0
- **THEN** nothing moves

### Requirement: The works can be seen
The case SHALL be one named part of the tree, so that the viewer hides it and
shows the gears turning.

#### Scenario: Case taken off
- **WHEN** the case is hidden in the viewer's tree
- **THEN** the worm, the reels and the rods are in sight and go on turning

