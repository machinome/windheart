## ADDED Requirements

### Requirement: The wind turns the machine
The machine SHALL turn by itself at the speed its `wind` control sets, and
stand still when it is 0.

#### Scenario: Wind at its default
- **WHEN** the machine is opened and time passes
- **THEN** the worm turns, the reels follow and the pump works

#### Scenario: No wind
- **WHEN** `wind` is 0
- **THEN** nothing moves

### Requirement: Views explain the machine
The viewer SHALL offer the whole machine, the gears that turn each other, and
the way from a reel to the pump.

#### Scenario: Choosing a view
- **WHEN** a view is chosen
- **THEN** only the parts that idea needs are shown and the machine goes on turning
