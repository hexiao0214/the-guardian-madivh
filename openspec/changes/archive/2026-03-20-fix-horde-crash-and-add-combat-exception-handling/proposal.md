# Proposal: Fix Horde Crash and Add Combat Exception Handling

## Why

The game crashes when horde enemies (e.g., Grunt) are spawned and enter combat. Analysis reveals two critical issues:

1. **JSON Config Mismatch**: `enemy.json` uses `Goblin` keys while code expects `Grunt`, causing `KeyError` when accessing `tool.HORDE_RECT["Grunt"]`
2. **Missing Frame Protection**: `Horde.loadFrames()` has no protection against empty frame lists, causing `IndexError` on `frame_list[0].get_rect()`

Additionally, combat code lacks proper exception handling, making debugging difficult.

## What Changes

1. **Fix enemy.json Config**: Update `Goblin` entries to `Grunt` to match `constants.py` definitions
2. **Add Defensive Frame Loading**: Protect `loadFrames()` against missing graphics and empty frame lists
3. **Add Combat Exception Handling**: Wrap combat update loops with try/catch blocks and logging
4. **Add Entity Validation**: Verify entity has required frames before combat operations

## Capabilities

### New Capabilities

- `horde-error-recovery`: Graceful error handling for missing frames, enabling game to continue even if some graphics fail to load
- `combat-debug-logging`: Comprehensive exception handling in combat code for easier debugging

### Modified Capabilities

- None (implementation fixes, no requirement changes)

## Impact

- **Files Modified**:
  - `source/data/entity/enemy.json` - Fix config keys
  - `source/component/horde.py` - Add frame validation and error recovery
  - `source/state/level.py` - Add combat exception handling
- **No Breaking Changes**: These are bug fixes that improve stability
- **Testing Required**: Verify horde spawning works correctly at game start
