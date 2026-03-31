## ADDED Requirements

### Requirement: Spritesheet atlas reference configuration
The system SHALL support referencing a shared spritesheet atlas for multiple animations.

#### Scenario: Configure shared atlas for multiple animations
- **WHEN** the configuration contains `"atlas": "shared_creatures.json"` for animation `"ArcaneNormal"`
- **THEN** the system SHALL load frames from the referenced atlas file

#### Scenario: Multiple animations sharing same atlas
- **WHEN** `"ArcaneNormal"` and `"ArcaneAttack"` both reference `"creatures.json"`
- **THEN** the system SHALL only parse the atlas once and reuse the parsed data

### Requirement: Atlas path resolution
The system SHALL resolve atlas file paths relative to the resources directory.

#### Scenario: Atlas file in graphics directory
- **WHEN** an animation config specifies `"atlas": "creatures.json"`
- **THEN** the system SHALL look for the atlas at `resources/graphics/creatures.json`

#### Scenario: Atlas file in subdirectory
- **WHEN** an animation config specifies `"atlas": "atlasses/creatures.json"`
- **THEN** the system SHALL look for the atlas at `resources/graphics/atlasses/creatures.json`

### Requirement: Animation name mapping
The system SHALL map animation names to spritesheet animation sequences.

#### Scenario: Map to specific animation sequence
- **WHEN** the config contains `"animation": "arcane_idle"` for animation `"ArcaneNormal"`
- **THEN** the system SHALL extract frames corresponding to `"arcane_idle"` sequence from the atlas

#### Scenario: Use all frames when no animation specified
- **WHEN** the config has spritesheet mode but no `"animation"` key
- **THEN** the system SHALL extract all frames from the spritesheet in row-major order

### Requirement: Atlas caching
The system SHALL cache parsed atlas data to avoid redundant parsing.

#### Scenario: Cache atlas after first load
- **WHEN** an atlas file is loaded for the first time
- **THEN** the system SHALL cache the parsed atlas data

#### Scenario: Reuse cached atlas for different animations
- **WHEN** animation `"A"` and animation `"B"` both reference the same cached atlas
- **THEN** the system SHALL use the cached data without re-parsing the file
