# Proposal: Add Mouse Click Testing Capability

## Why

The game currently requires manual mouse interaction to test gameplay features like placing plants, collecting sun, and managing cards. This makes automated testing difficult, especially for regression testing after bug fixes (e.g., the horde crash and mage attack range issues we fixed).

## What Changes

1. **Add TestHelper class**: A new testing utility class that provides programmatic mouse click simulation
2. **Add click_card()**: Simulate clicking cards in the menu bar
3. **Add click_position()**: Simulate clicking at specific screen coordinates
4. **Add place_plant()**: Helper to select a card and place a plant in one call
5. **Add collect_sun()**: Helper to collect all visible sun resources
6. **Create testing examples**: Show how to use the TestHelper for common test scenarios

## Capabilities

### New Capabilities

- `mouse-click-simulation`: Programmatic mouse click simulation for automated testing
- `test-helper-api`: High-level test helper methods for common testing scenarios

### Modified Capabilities

- None

## Impact

- **New File**: `source/testing/test_helper.py`
- **New Directory**: `source/testing/`
- **Dependencies**: Uses existing Level state and menubar components
- **Testing Benefits**: Enables automated regression testing for plant placement, card selection, and combat scenarios
