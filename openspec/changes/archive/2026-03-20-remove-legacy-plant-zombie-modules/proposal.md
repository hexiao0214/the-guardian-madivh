# Proposal: Remove Legacy Plant and Zombie Modules

## Why

The project currently has confusing duplicate module names:
- `plant.py` and `zombie.py` - legacy modules (no longer actively used)
- `alliance.py` and `horde.py` - current modules containing the actual game logic

This naming confusion causes:
- Difficulty understanding which module to import
- Code maintainability issues
- Confusion for new developers

The legacy `plant.py` and `zombie.py` modules are no longer imported by any active code; `level.py` uses aliases `plant = alliance` and `zombie = horde`.

## What Changes

1. **DELETE**: Remove `source/component/plant.py` (legacy file, 38KB)
2. **DELETE**: Remove `source/component/zombie.py` (legacy file, 16KB)
3. **UPDATE**: Clean up `source/component/__init__.py` comments
4. **VERIFY**: Ensure game still runs correctly after removal

## Capabilities

### New Capabilities

None - this is a cleanup/refactoring change

### Modified Capabilities

None - no requirement changes, only file reorganization

## Impact

### Files Removed
- `source/component/plant.py`
- `source/component/zombie.py`

### Files Updated
- `source/component/__init__.py` - remove outdated comments

### Verified Working
- `source/state/level.py` - uses `plant = alliance` and `zombie = horde` aliases
- `source/component/alliance.py` - contains all plant classes
- `source/component/horde.py` - contains all zombie classes

### Breaking Changes
**BREAKING**: Any code that imports `component.plant` or `component.zombie` directly will fail after this change. No such imports found in active codebase.
