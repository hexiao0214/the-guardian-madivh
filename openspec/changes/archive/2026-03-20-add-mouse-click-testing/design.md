## Context

The game uses Pygame's State pattern where `Level.update()` receives `mouse_pos` and `mouse_click` parameters. Currently, these come from `tool.Control.update()` which reads from Pygame's event queue.

**Current Mouse Flow:**
```
pg.event.get() → tool.Control.mouse_pos/mouse_click → Level.update(mouse_pos, mouse_click)
  → menubar.checkCardClick() → addPlant() → etc.
```

**Goal**: Create a TestHelper that can programmatically trigger the same interactions.

## Goals / Non-Goals

**Goals:**
- Create TestHelper class that simulates mouse clicks without real input
- Provide high-level methods for common testing scenarios
- Enable automated regression testing

**Non-Goals:**
- Not creating a full test framework
- Not modifying existing game logic
- Not adding screenshot comparison or visual testing

## Decisions

### Decision 1: TestHelper as Level wrapper

**Chosen**: TestHelper takes Level instance and calls its methods

```python
class TestHelper:
    def __init__(self, level):
        self.level = level
    
    def click_position(self, x, y):
        # Simulate clicking at screen coordinates
        result = self.level.menubar.checkCardClick((x, y))
        if result:
            self.level.setupMouseImage(result[0], result[1])
        elif self.level.drag_plant:
            self.level.addPlant()
```

**Rationale**: Direct access to Level state, no need to simulate pygame events

**Alternative Considered**: Simulate pygame events
- Rejected: More complex, requires event queue manipulation

### Decision 2: Grid-based helper methods

**Chosen**: Provide grid-based placement methods

```python
def place_plant(self, grid_x, grid_y, plant_name):
    """Calculate screen position from grid coordinates and place plant"""
```

**Rationale**: Grid positions are stable across different screen sizes, easier to write tests

### Decision 3: Return values for assertions

**Chosen**: Methods return success/failure for test assertions

```python
def click_card(self, index) -> bool:
    """Returns True if card was clicked successfully"""
```

**Rationale**: Enables test assertions like `assert test_helper.click_card(1)`

## Risks / Trade-offs

| Risk | Mitigation |
|------|------------|
| Game state changes break tests | Keep tests focused and independent |
| TestHelper depends on internal Level methods | Document which methods are used |
| Tests become flaky with timing | Add wait helper for async operations |

## Open Questions

1. Should we add a `wait_for_condition()` helper for async testing?
2. Should we support replaying recorded click sequences?
3. Do we need screenshot comparison for visual regression?
