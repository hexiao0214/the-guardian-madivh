## ADDED Requirements

### Requirement: Combat update loop handles exceptions gracefully

When an exception occurs during combat entity updates, the system SHALL catch the exception, log detailed error information, and continue the game loop.

#### Scenario: Exception during zombie update
- **WHEN** a zombie entity update raises an exception
- **THEN** system SHALL catch the exception without terminating
- **AND** system SHALL log the full stack trace at ERROR level
- **AND** system SHALL log the entity name, entity type, and current state
- **AND** system SHALL continue processing remaining entities

#### Scenario: Exception during plant update
- **WHEN** a plant entity update raises an exception
- **THEN** system SHALL catch the exception without terminating
- **AND** system SHALL log the full stack trace at ERROR level
- **AND** system SHALL continue processing remaining entities

#### Scenario: Exception during collision detection
- **WHEN** collision detection raises an exception
- **THEN** system SHALL catch the exception without terminating
- **AND** system SHALL log the full stack trace at ERROR level
- **AND** system SHALL skip the failed collision check and continue

### Requirement: Entity creation logs success/failure

When a combat entity is created, the system SHALL log whether creation succeeded or failed.

#### Scenario: Successful zombie creation
- **WHEN** `createZombie()` successfully instantiates a zombie entity
- **THEN** system SHALL log a DEBUG message with entity type and map_y position
- **AND** entity SHALL be added to appropriate zombie_groups

#### Scenario: Zombie creation failure
- **WHEN** `createZombie()` fails to instantiate a zombie entity
- **THEN** system SHALL log an ERROR message with the failed entity name
- **AND** system SHALL log the full stack trace
- **AND** system SHALL skip adding the entity to groups
- **AND** system SHALL continue processing zombie_list

### Requirement: Exception information includes entity context

When logging exceptions, the system SHALL include sufficient context to identify the problematic entity.

#### Scenario: Logging context for zombie attack
- **WHEN** an exception occurs during zombie attack logic
- **THEN** log SHALL include: entity name, entity class, current health, current state, prey reference if applicable

#### Scenario: Logging context for plant damage
- **WHEN** an exception occurs during plant taking damage
- **THEN** log SHALL include: plant name, plant type, current health, damage amount
