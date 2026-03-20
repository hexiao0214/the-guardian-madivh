## ADDED Requirements

### Requirement: TestHelper can simulate mouse click at position

The TestHelper class SHALL provide a method to simulate clicking at specific screen coordinates, which triggers the same logic as real mouse clicks.

#### Scenario: Click on card in menu bar
- **WHEN** test calls `click_position()` with card coordinates
- **THEN** TestHelper SHALL call `level.menubar.checkCardClick()` with the position
- **AND** SHALL return the result if a card was clicked

#### Scenario: Click to place plant when dragging
- **WHEN** a card is selected (drag_plant is True) and click_position() is called
- **THEN** TestHelper SHALL call `level.addPlant()` to place the plant

### Requirement: TestHelper can click cards by index

The TestHelper class SHALL provide a method to click a card by its index in the menu bar, calculating the correct screen position automatically.

#### Scenario: Click card by index
- **WHEN** test calls `click_card(1)` to click the second card
- **THEN** TestHelper SHALL calculate card position as PANEL_X_START + (index + 1) * PANEL_X_INTERNAL
- **AND** SHALL call `level.menubar.checkCardClick()` with that position
- **AND** SHALL return True if the card was successfully clicked

### Requirement: TestHelper can place plants by grid position

The TestHelper class SHALL provide a method to select a card and place a plant in a single call using grid coordinates.

#### Scenario: Place plant by grid position
- **WHEN** test calls `place_plant(grid_x, grid_y, plant_name)`
- **THEN** TestHelper SHALL find the card matching plant_name
- **AND** SHALL click the card to select it
- **AND** SHALL calculate screen position from grid coordinates
- **AND** SHALL click to place the plant
- **AND** SHALL return True if placement was successful

### Requirement: TestHelper can collect sun resources

The TestHelper class SHALL provide a method to collect all visible sun resources by clicking on them.

#### Scenario: Collect all visible sun
- **WHEN** test calls `collect_sun()`
- **THEN** TestHelper SHALL iterate through all sun sprites in `level.mana_group`
- **AND** SHALL call `sun.checkCollision()` for each sun's position
- **AND** SHALL return the count of collected sun

### Requirement: TestHelper methods return success status

All TestHelper methods that perform actions SHALL return a boolean indicating success or failure for use in test assertions.

#### Scenario: Method returns True on success
- **WHEN** test calls `click_card(0)` and the card exists and is clickable
- **THEN** method SHALL return True

#### Scenario: Method returns False on failure
- **WHEN** test calls `click_card(99)` with an invalid index
- **THEN** method SHALL return False
