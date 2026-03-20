## ADDED Requirements

### Requirement: Horde entity loads frames gracefully

When a horde entity (Grunt, OrcWarrior, etc.) loads its sprite frames, the system SHALL log a warning if the required graphics are missing and continue with available resources instead of crashing.

#### Scenario: Missing GFX resource
- **WHEN** horde entity tries to load frames with a GFX key that doesn't exist in tool.GFX
- **THEN** system SHALL log a WARNING message with the missing GFX key name
- **AND** system SHALL NOT raise an exception
- **AND** system SHALL attempt to use fallback behavior

#### Scenario: Empty frame list
- **WHEN** horde entity tries to load frames and the frame list is empty
- **THEN** system SHALL log a WARNING message with the affected entity name
- **AND** system SHALL NOT raise an IndexError
- **AND** entity SHALL remain in a valid state (even if visually incomplete)

### Requirement: Horde entity validates frame availability

Before accessing sprite frames, the system SHALL verify that the frame list contains at least one frame.

#### Scenario: Frame access with empty list
- **WHEN** code tries to access `frames[frame_index]` and frames list is empty
- **THEN** system SHALL log an ERROR message
- **AND** system SHALL set entity to dead state and remove from game
- **AND** game SHALL continue running

### Requirement: Enemy JSON config matches code constants

The enemy.json configuration file SHALL use entity names that match the constants defined in constants.py.

#### Scenario: Grunt entity name mismatch
- **WHEN** code accesses `tool.HORDE_RECT["Grunt"]`
- **THEN** enemy.json SHALL contain a "Grunt" key with valid image rect data
- **AND** enemy.json SHALL NOT contain a conflicting "Goblin" key for the base grunt type

#### Scenario: All horde types have valid config
- **WHEN** any horde entity type is instantiated
- **THEN** the corresponding key SHALL exist in enemy.json
- **AND** the key SHALL contain x, width properties for image cropping
