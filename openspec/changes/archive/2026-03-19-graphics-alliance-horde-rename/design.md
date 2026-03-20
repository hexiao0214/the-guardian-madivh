## Context

The codebase has been refactored to use Alliance/Horde terminology in Python code (Plant→Alliance, Zombie→Horde, Bullet→MagicBolt). The graphics directories still use the old naming convention, creating inconsistency between code and file system.

**Current Graphics Structure:**
- `resources/graphics/Plants/` - Alliance entities
- `resources/graphics/Zombies/` - Horde enemies
- `resources/graphics/Bullets/` - Projectiles
- `resources/graphics/Cards/` - Card images

**Sprite Naming Convention:**
Sprites are loaded by name from `tool.GFX` dictionary. The keys match constants like `c.MAGE = "Mage"`. Directory names must match the sprite names used in code.

## Goals / Non-Goals

**Goals:**
- Rename top-level graphics directories to Alliance/Horde convention
- Rename subdirectories to match new class names
- Ensure sprite loading still works after renaming

**Non-Goals:**
- No code changes - sprite loading is name-based, directories don't need to match classes
- No backward compatibility needed for directories (unlike code aliases)
- No new sprites - purely organizational rename

## Decisions

### 1. Directory Rename Strategy
**Decision:** Use `git mv` or OS rename commands to rename directories
**Rationale:** Simple, preserves git history for files, no code changes needed

### 2. Sprite File Renaming
**Decision:** Rename sprite files to match new sprite name constants
**Rationale:** Sprite names in tool.GFX are defined by constants. If constants changed sprite names, files should match.

### 3. Execution Order
**Decision:** Rename directories first, then sprite files
**Rationale:** Easier to track progress, can verify at each step

### 4. Card Images
**Decision:** Rename card PNG files to match new card constants
**Rationale:** Cards are loaded by `c.CARD_MAGE = "card_mage"` etc.

## Risks / Trade-offs

**[Risk]** Sprite loading breaks if file names don't match constants
**→ Mitigation:** Verify game runs after each batch of renames. Keep backup until verified.

**[Risk]** Large number of files (100+) makes renaming tedious
**→ Mitigation:** Use batch rename scripts or tools

**[Risk]** Git history for renamed files may be harder to track
**→ Mitigation:** Use `git mv` to preserve history

## Migration Plan

1. Create backup of resources/graphics directory
2. Rename top-level directories (Plants→Alliance, Zombies→Horde, Bullets→MagicBolts)
3. Rename subdirectories within each
4. Rename sprite files within subdirectories
5. Rename Cards/ directory files
6. Run game to verify sprite loading works
7. Delete backup if verification passes

## Open Questions

- Should we also rename sprite subdirectories within the entity folders (e.g., ZombieAttack→HordeAttack)?
- Some sprite names already match (Goblin, OrcWarrior, etc.) - only rename where names differ
