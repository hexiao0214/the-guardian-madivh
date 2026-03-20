## Context

The game crashes when horde enemies (Grunt, OrcWarrior, etc.) spawn and enter combat. Root cause analysis identified:

1. **enemy.json Key Mismatch**: Code uses `c.GRUNT = "Grunt"` but JSON has `"Goblin"` keys
2. **No Frame Validation**: `loadFrames()` crashes with `IndexError` if frame list is empty
3. **No Combat Exception Handling**: Crashes in combat loops terminate the entire game

**Current State**: The game uses a Plants vs Zombies-style architecture with:
- `source/component/horde.py` - Enemy entities (Grunt, OrcWarrior, etc.)
- `source/state/level.py` - Combat update loop
- `source/data/entity/enemy.json` - Image rect configuration
- `source/tool.py` - Graphics loading and GFX dictionary

## Goals / Non-Goals

**Goals:**
- Fix KeyError when accessing `tool.HORDE_RECT["Grunt"]` by updating enemy.json
- Prevent IndexError when frames fail to load
- Add exception handling to combat loops for graceful error recovery
- Log detailed error information for debugging

**Non-Goals:**
- Not modifying game graphics or assets
- Not changing core game mechanics
- Not adding new horde types
- Not refactoring the entire codebase

## Decisions

### Decision 1: Fix enemy.json vs. Modify constants.py

**Chosen**: Fix `enemy.json` to use `Grunt` instead of `Goblin`

**Rationale**: 
- `constants.py` is the authoritative source for entity names
- Assets are already named correctly (Grunt folder exists)
- Changing constants would break other references

**Alternative Considered**: Change constants to match JSON
- Rejected because `Grunt` is semantically correct for the fantasy theme

### Decision 2: Defensive Frame Loading

**Chosen**: Add validation in `loadFrames()` to handle missing GFX entries

**Implementation**:
```python
def loadFrames(self, frames, name, image_x, colorkey=c.BLACK):
    if name not in tool.GFX:
        logger.warning(f"Missing GFX for '{name}', using fallback")
        # Return minimal fallback behavior
        return
    frame_list = tool.GFX[name]
    if not frame_list:
        logger.warning(f"Empty frame list for '{name}'")
        return
    # ... rest of loading
```

**Alternative Considered**: Check at entity creation
- Rejected because logging happens at init time, making debugging harder

### Decision 3: Exception Handling Strategy

**Chosen**: Wrap combat update loops with try/catch and continue on error

**Implementation**:
```python
def play(self, mouse_pos, mouse_click):
    try:
        # ... existing combat logic
    except Exception as e:
        logger.exception(f"Combat error: {e}")
        # Continue game loop, entity will be cleaned up on next update
```

**Rationale**: 
- Game can continue even if one entity fails
- Detailed logging for post-mortem debugging
- Entities with errors can self-destruct gracefully

## Risks / Trade-offs

| Risk | Mitigation |
|------|------------|
| Some frames missing, entities look wrong | Log warning, use fallback image if available |
| Exception swallowing masks real bugs | Log full stack trace, add DEBUG mode |
| Performance impact of exception handling | Only catch specific sections, use minimal overhead |

## Open Questions

1. Should we add a "debug mode" that shows missing resources on screen?
2. Should failed entities be killed immediately or allowed to continue?
3. Do we need to validate all entity types at game start?
