## ADDED Requirements

### Requirement: Ranged plants have configurable attack range

Plants that shoot projectiles (ranged plants) SHALL have an `attack_range` attribute that determines how far they can detect and attack zombies. Plants with `attack_range = 0` are melee plants and use traditional proximity checks.

#### Scenario: Melee plant attack range check
- **WHEN** a melee plant (attack_range=0) checks if it can attack a zombie
- **THEN** it SHALL return True only if `plant.rect.x <= zombie.rect.right` (zombie has reached the plant)

#### Scenario: Ranged plant continues attacking as zombie approaches
- **WHEN** a ranged plant (attack_range > 0) has a zombie in its attack range
- **THEN** it SHALL continue attacking regardless of how close the zombie gets to the plant
- **AND** it SHALL attack any zombie to its right within `attack_range` pixels

### Requirement: Mage class uses full screen attack range

The Mage (ArcaneShooter) class SHALL have an attack_range equal to SCREEN_WIDTH, enabling it to attack any zombie on the screen.

#### Scenario: Mage attacks zombie at far right of screen
- **WHEN** a Mage exists and a zombie is anywhere to the right of the Mage
- **THEN** the Mage SHALL attack the zombie (if no other zombies are closer)

#### Scenario: Mage continues attacking when zombie gets very close
- **WHEN** a zombie walks toward a Mage until it reaches the Mage's position
- **THEN** the Mage SHALL NOT stop attacking as long as the zombie is within range

### Requirement: FireMage, ArcaneMage, IceMage use full screen attack range

FireMage, ArcaneMage, and IceMage classes SHALL have attack_range equal to SCREEN_WIDTH.

#### Scenario: Multi-shot mage attacks zombies at distance
- **WHEN** a FireMage exists and zombies are on screen
- **THEN** the FireMage SHALL fire two projectiles at the nearest zombie

### Requirement: ScaredyMystic uses extended attack range

The ScaredyMystic class SHALL have attack_range equal to GRID_X_SIZE * 2, giving it extended range compared to melee plants but shorter than full-screen ranged plants.

#### Scenario: ScaredyMystic attacks from safe distance
- **WHEN** a ScaredyMystic exists and a zombie enters within 2 grid cells
- **THEN** the ScaredyMystic SHALL attack the zombie

### Requirement: Attack animation loads with fallback

Plants that have attack animations SHALL attempt to load them during initialization. If the animation frames are missing, the plant SHALL log a warning and continue operating with idle frames.

#### Scenario: Attack animation exists
- **WHEN** a plant's attack animation frames exist in tool.GFX
- **THEN** the plant SHALL load and use attack animation frames during attacks

#### Scenario: Attack animation missing
- **WHEN** a plant's attack animation frames do NOT exist in tool.GFX
- **THEN** the plant SHALL log a WARNING message
- **AND** the plant SHALL continue to attack using idle frames (or no animation)
