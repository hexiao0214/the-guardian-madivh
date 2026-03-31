## ADDED Requirements

### Requirement: AnimationLoadMode enumeration
The system SHALL define an `AnimationLoadMode` enumeration with two values: `FRAMES` and `SPRITESHEET`.

#### Scenario: FRAMES mode defined
- **WHEN** `AnimationLoadMode.FRAMES` is accessed
- **THEN** the value SHALL be `"frames"`

#### Scenario: SPRITESHEET mode defined
- **WHEN** `AnimationLoadMode.SPRITESHEET` is accessed
- **THEN** the value SHALL be `"spritesheet"`

### Requirement: Animation load configuration loading
The system SHALL load animation load configuration from `animation_load_config.json` at startup.

#### Scenario: Load valid configuration file
- **WHEN** `animation_load_config.json` exists and is valid JSON
- **THEN** the system SHALL parse the configuration and store it for runtime lookup

#### Scenario: Configuration file missing
- **WHEN** `animation_load_config.json` does not exist
- **THEN** the system SHALL use `FRAMES` as the default mode for all animations

#### Scenario: Configuration file malformed
- **WHEN** `animation_load_config.json` contains invalid JSON
- **THEN** the system SHALL log an error and use `FRAMES` as the default mode

### Requirement: Per-animation load mode lookup
The system SHALL provide a function to lookup the load mode for a given animation name.

#### Scenario: Animation with explicit mode in config
- **WHEN** `get_animation_load_mode("ArcaneNormal")` is called and the config contains `"ArcaneNormal": {"mode": "spritesheet"}`
- **THEN** the system SHALL return `AnimationLoadMode.SPRITESHEET`

#### Scenario: Animation without explicit mode
- **WHEN** `get_animation_load_mode("SomeAnimation")` is called and the config does not contain `"SomeAnimation"`
- **THEN** the system SHALL return `AnimationLoadMode.FRAMES`

#### Scenario: Check default mode in config
- **WHEN** `get_animation_load_mode("AnyAnimation")` is called and the config has `"default_mode": "spritesheet"`
- **THEN** the system SHALL return the configured default mode when animation is not explicitly listed

### Requirement: Condition-based loading based on configuration
The system SHALL select the appropriate loading method based on the animation's configured load mode.

#### Scenario: Load with FRAMES mode
- **WHEN** an animation's load mode is `FRAMES`
- **THEN** the system SHALL use `load_image_frames()` to load from directory

#### Scenario: Load with SPRITESHEET mode
- **WHEN** an animation's load mode is `SPRITESHEET`
- **THEN** the system SHALL use `load_spritesheet_frames()` to load from spritesheet
