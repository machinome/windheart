# gear-train Specification

## Purpose
How the worm turns the two reels, and how their gears fit.
## Requirements
### Requirement: The worm turns both reels in opposite senses
The worm SHALL have 3 starts and each reel's central gear 40 teeth, so that the
two reels turn once, in opposite senses, for 40/3 turns of the worm.

#### Scenario: Forty turns of the worm
- **WHEN** the worm turns 40 times
- **THEN** one reel has turned 3 times one way and the other 3 times the other way

### Requirement: The gears mesh without cutting each other
The worm and each central gear, and the herringbone gears of one reel and those
of the other, SHALL share no more than 0.05 mm³ at any position of the
teeth, and SHALL overlap by more than that when one of them is turned half a
tooth.

#### Scenario: Through one tooth
- **WHEN** the worm carries a reel through the travel of one tooth
- **THEN** no pair of gears in mesh shares more than 0.05 mm³

#### Scenario: Half a tooth out
- **WHEN** one gear of a pair is turned half a tooth from its place
- **THEN** the pair overlaps by more than 1 mm³

### Requirement: Each reel is one part
Each reel SHALL be one body holding its central gear, its two herringbone gears
and the hubs between them.

#### Scenario: Bodies of a reel
- **WHEN** the solid of a reel is counted
- **THEN** it is one

