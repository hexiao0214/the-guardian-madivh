## ADDED Requirements

### Requirement: Transparent integration with frame array loading
The spritesheet loading system SHALL produce output that is functionally identical to `load_image_frames()` output.

#### Scenario: Return type compatibility
- **WHEN** `load_spritesheet_frames()` returns frames for an animation
- **THEN** the return type SHALL be `List[pg.Surface]` identical to `load_image_frames()` return type

#### Scenario: Direct assignment to animation frames
- **WHEN** spritesheet frames are assigned to `entity.walk_frames`
- **THEN** the entity's `animation()` method SHALL work without modification

### Requirement: Auto-detection of spritesheet resources
The graphics loading system SHALL automatically detect and load spritesheet resources alongside traditional frame directories.

#### Scenario: Detect spritesheet atlas in directory
- **WHEN** `load_all_gfx()` scans a directory containing both frame images and a spritesheet atlas
- **THEN** the system SHALL prioritize the spritesheet atlas when both formats are available

#### Scenario: Fallback to frame directory when no atlas
- **WHEN** a directory contains frame images but no spritesheet atlas
- **THEN** the system SHALL fall back to traditional `load_image_frames()` loading

### Requirement: JSON configuration extension
The existing entity JSON configuration files SHALL support spritesheet definitions.

#### Scenario: Extend creature.json with spritesheet config
- **WHEN** `creature.json` contains a `spritesheet_atlas` section
- **THEN** the system SHALL load spritesheet frames using the specified atlas

#### Scenario: Extend enemy.json with spritesheet config
- **WHEN** `enemy.json` contains a `spritesheet_atlas` section
- **THEN** the system SHALL load spritesheet frames using the specified atlas

### Requirement: Backward compatibility
Existing code using frame arrays SHALL continue to work without modification.

#### Scenario: No change to Horde.loadFrames() interface
- **WHEN** `Horde.loadFrames()` is called with existing parameters
- **THEN** the method SHALL continue to accept the same arguments and work as before

#### Scenario: No change to Alliance.loadFrames() interface
- **WHEN** `Alliance.loadFrames()` is called with existing parameters
- **THEN** the method SHALL continue to accept the same arguments and work as before
