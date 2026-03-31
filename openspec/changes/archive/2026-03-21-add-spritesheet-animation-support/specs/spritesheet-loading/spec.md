## ADDED Requirements

### Requirement: TexturePacker JSON Hash format support
The system SHALL support loading spritesheets exported in TexturePacker JSON Hash format.

#### Scenario: Load valid TexturePacker JSON Hash atlas
- **WHEN** `load_spritesheet_atlas()` is called with a valid JSON file path
- **THEN** the system SHALL parse the JSON and return a dictionary containing `frames`, `animations`, and `meta` data

#### Scenario: Handle missing atlas file
- **WHEN** the specified JSON atlas file does not exist
- **THEN** the system SHALL return an empty dictionary and log a warning

#### Scenario: Handle malformed JSON
- **WHEN** the JSON file is invalid or corrupted
- **THEN** the system SHALL return an empty dictionary and log an error with details

### Requirement: Frame extraction from spritesheet
The system SHALL extract individual frames from a spritesheet image based on JSON atlas definitions.

#### Scenario: Extract frames by animation name
- **WHEN** `load_spritesheet_frames()` is called with a spritesheet image and atlas specifying animation frames
- **THEN** the system SHALL return a list of `pg.Surface` objects for the specified animation sequence

#### Scenario: Extract frames with custom frame rect
- **WHEN** the atlas does not contain per-frame coordinates and only specifies `frame_width` and `frame_height`
- **THEN** the system SHALL extract frames using uniform grid layout

#### Scenario: Apply colorkey to extracted frames
- **WHEN** frames are extracted from a spritesheet
- **THEN** the system SHALL apply the specified colorkey to all extracted frames

#### Scenario: Apply scale factor to extracted frames
- **WHEN** frames are extracted from a spritesheet with a scale parameter
- **THEN** the system SHALL scale all extracted frames by the specified factor

### Requirement: Spritesheet atlas caching
The system SHALL cache parsed spritesheet atlas data to avoid redundant JSON parsing.

#### Scenario: Cache hit on subsequent atlas load
- **WHEN** the same atlas file is loaded multiple times
- **THEN** the system SHALL parse the JSON only once and return cached data for subsequent calls

#### Scenario: Cache miss for different atlas file
- **WHEN** different atlas files are loaded
- **THEN** the system SHALL parse each unique file and maintain separate cache entries
