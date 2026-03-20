## Context

The game "Guardian Magic World" is a Python/Pygame tower defense game derived from Plants vs Zombies. While the visual theme has been partially updated to fantasy (Magic Creatures instead of plants), the underlying class names remain `Plant` and `Zombie`. Additionally, the graphics folder structure uses `Plants/`, `Zombies/`, and `Bullets/` directories that don't match the intended Alliance vs Horde theme. The class names for ranged attackers (`ArcaneShooter`, `ArcaneRepeater`, `ArcaneTriple`) and projectiles (`Bullet`) also need more fantasy-appropriate names. This creates a disconnect between the game lore and the codebase structure.

**Current State:**
- `source/component/plant.py` - Contains Plant subclasses (ArcaneShooter, MysticFlower, etc.)
- `source/component/zombie.py` - Contains 6 Zombie subclasses (NormalZombie, ConeHeadZombie, etc.)
- `source/constants.py` - Has `PLANT_*`, `ZOMBIE_*`, `ARCANE_*`, `BULLET_*` constant namespaces
- `source/state/level.py` - Imports and uses both modules extensively
- `resources/graphics/Plants/` - Contains Alliance unit sprites
- `resources/graphics/Zombies/` - Contains Horde enemy sprites
- `resources/graphics/Bullets/` - Contains projectile sprites

**Constraints:**
- Sprite loading uses `tool.GFX` dictionary with keys matching constant values (e.g., `c.MAGE = "Mage"`)
- Game mechanics remain unchanged
- No external dependencies to update

## Goals / Non-Goals

**Goals:**
1. Rename `Plant` class hierarchy to `Alliance` class hierarchy
2. Rename `Zombie` class hierarchy to `Horde` class hierarchy
3. Rename `Bullet` class to `MagicBolt`
4. Rename ranged attacker classes: `ArcaneShooter` → `Mage`, `ArcaneRepeater` → `FireMage`, `ArcaneTriple` → `ArcaneMage`
5. Rename file `plant.py` → `alliance.py` and `zombie.py` → `horde.py`
6. Update all constants to match new class names
7. Update method names that reference plant/zombie (e.g., `showPlant` → `showAlliance`)
8. Update JSON configuration files
9. Rename graphics directories to match code naming convention
10. Rename sprite files to match new constant values

**Non-Goals:**
1. No game mechanic changes
2. No balance adjustments
3. No documentation updates (README, etc.)
4. No external dependency updates

## Decisions

### Decision 1: Rename Ranged Attacker Classes
**Choice:** Rename ArcaneShooter → Mage, ArcaneRepeater → FireMage, ArcaneTriple → ArcaneMage

| Current Class | New Class | Rationale |
|--------------|-----------|-----------|
| ArcaneShooter | Mage | Simple, clear fantasy ranged attacker |
| ArcaneRepeater | FireMage | Double-fire, fire-themed |
| ArcaneTriple | ArcaneMage | Triple-fire, arcane-themed |

**Alternatives Considered:**
- Keep Arcane* names: Work but "Mage" is more intuitive
- Warrior/SpearMaster/etc: Less clear for ranged attackers

### Decision 2: Rename Bullet to MagicBolt
**Choice:** Rename `Bullet` class to `MagicBolt`

**Rationale:** "Bullet" is a modern firearm term inappropriate for a fantasy game. "MagicBolt" is more evocative and fits the magical theme.

**Alternatives Considered:**
- Keep "Bullet": Doesn't fit fantasy theme
- "Projectile": Too generic, loses magic flavor
- "Spell": Too generic for all projectile types

### Decision 3: Rename Zombie Subclasses to WoW Horde Units
**Choice:** Map zombie types to WoW faction equivalents

| Current | New | Rationale |
|---------|-----|-----------|
| NormalZombie | Grunt | Basic melee infantry |
| ConeHeadZombie | OrcWarrior | Armored warrior |
| BucketHeadZombie | OrcChieftain | Elite heavy armor |
| FlagZombie | Troll | Flag bearer + regeneration |
| NewspaperZombie | Skeleton | Paper-thin defense |

### Decision 4: Update JSON Keys
**Choice:** Update JSON keys but keep string values matching sprite filenames

```json
// Before
{ "plant_image_rect": {...} }
{ "zombie_image_rect": {...} }

// After  
{ "alliance_image_rect": {...} }
{ "horde_image_rect": {...} }
```

**Rationale:** Sprite filenames are external assets that must match constant values. JSON keys can be updated to match code naming.

### Decision 5: Rename Graphics Directory Structure
**Choice:** Rename directories to match code naming convention

| Current Path | New Path |
|--------------|----------|
| `resources/graphics/Plants/` | `resources/graphics/Alliance/` |
| `resources/graphics/Zombies/` | `resources/graphics/Horde/` |
| `resources/graphics/Bullets/` | `resources/graphics/MagicBolts/` |

**Important Note:** The sprite loading function `load_all_gfx()` in `tool.py` uses `os.listdir()` to recursively find all sprite files. The GFX dictionary keys are derived from subdirectory names, not hardcoded paths. After renaming directories and updating constants, sprite keys must match the new constant values.

### Decision 6: Sprite File Renaming Strategy
**Choice:** Rename ALL sprite subdirectories and files to match new entity names

| Old Directory | New Directory | Old File Pattern | New File Pattern |
|--------------|---------------|------------------|------------------|
| `Alliance/ArcaneShooter/` | `Alliance/Mage/` | `ArcaneShooter_*.png` | `Mage_*.png` |
| `Alliance/ArcaneRepeater/` | `Alliance/FireMage/` | `ArcaneRepeater_*.png` | `FireMage_*.png` |
| `Alliance/ArcaneTriple/` | `Alliance/ArcaneMage/` | `ArcaneTriple_*.png` | `ArcaneMage_*.png` |
| `Horde/NormalZombie/` | `Horde/Grunt/` | `Zombie_*.png` | `Horde_*.png` |
| `Horde/ConeheadZombie/` | `Horde/OrcWarrior/` | `ConeheadZombie_*.png` | `OrcWarrior_*.png` |
| `Horde/BucketheadZombie/` | `Horde/OrcChieftain/` | `BucketheadZombie_*.png` | `OrcChieftain_*.png` |
| `Horde/FlagZombie/` | `Horde/Troll/` | `FlagZombie_*.png` | `Troll_*.png` |
| `Horde/NewspaperZombie/` | `Horde/Skeleton/` | `NewspaperZombie_*.png` | `Skeleton_*.png` |

**Critical Dependency Order:**
1. Update constants FIRST
2. Update code SECOND
3. Rename sprite directories and files LAST

## Risks / Trade-offs

| Risk | Mitigation |
|------|------------|
| Sprite loading breaks if constants don't match sprite filenames | Update constants FIRST with new values matching planned sprite filenames |
| Sprite loading breaks if directory names don't match | Update directories to match new constant values |
| Import errors if module paths change | Update all import statements in level.py and other files |
| Level JSON files reference old entity names | Update `enemy_list` entries in level_*.json to match new constant values |

**Trade-off:** This is a large refactoring affecting code, constants, and graphics. Risk is moderate due to the dependency between constants and sprite names. Must follow strict order: Constants → Code → Graphics Directories → Sprite Files.

## Migration Plan

### Phase 1: Constants (lowest risk) - DO FIRST
1. Update `constants.py`:
   - Add new `ALLIANCE`, `HORDE` constants
   - Add `MAGE = "Mage"` (was `ARCANE_SHOOTER = "ArcaneShooter"`)
   - Add `FIRE_MAGE = "FireMage"` (was `ARCANE_REPEATER = "ArcaneRepeater"`)
   - Add `ARCANE_MAGE = "ArcaneMage"` (was `ARCANE_TRIPLE = "ArcaneTriple"`)
   - Add `MAGICBOLT_ARCANE = "ArcaneNormal"`, etc.
   - Add `GRUNT`, `ORC_WARRIOR`, `ORC_CHIEFTAIN`, `TROLL`, `SKELETON` constants
2. Keep old constants as aliases for backward compatibility
3. **DO NOT rename sprite files yet**

### Phase 2: Update Code Files
1. Copy `plant.py` → `alliance.py`
2. Rename `class Bullet` → `class MagicBolt`
3. Rename `class ArcaneShooter` → `class Mage`
4. Rename `class ArcaneRepeater` → `class FireMage`
5. Rename `class ArcaneTriple` → `class ArcaneMage`
6. Copy `zombie.py` → `horde.py`
7. Rename all Zombie subclasses to Horde equivalents
8. Update `level.py` imports and variable names
9. Update `tool.py` references
10. Update `menubar.py` card references
11. Update JSON configuration files

### Phase 3: Rename Graphics Directories (After Code is Updated)
1. Rename `resources/graphics/Plants/` → `resources/graphics/Alliance/`
2. Rename `resources/graphics/Zombies/` → `resources/graphics/Horde/`
3. Rename `resources/graphics/Bullets/` → `resources/graphics/MagicBolts/`

### Phase 4: Rename Alliance Sprite Subdirectories
1. Rename `Alliance/ArcaneShooter/` → `Alliance/Mage/`
2. Rename `Alliance/ArcaneRepeater/` → `Alliance/FireMage/`
3. Rename `Alliance/ArcaneTriple/` → `Alliance/ArcaneMage/`

### Phase 5: Rename Horde Sprite Subdirectories
1. Rename `Horde/NormalZombie/` → `Horde/Grunt/`
2. Rename `Horde/ConeheadZombie/` → `Horde/OrcWarrior/`
3. Rename `Horde/BucketheadZombie/` → `Horde/OrcChieftain/`
4. Rename `Horde/FlagZombie/` → `Horde/Troll/`
5. Rename `Horde/NewspaperZombie/` → `Horde/Skeleton/`

### Phase 6: Rename Sprite Files
1. Rename all `ArcaneShooter*.png` → `Mage*.png`
2. Rename all `ArcaneRepeater*.png` → `FireMage*.png`
3. Rename all `ArcaneTriple*.png` → `ArcaneMage*.png`
4. Rename all `Zombie*.png` → `Horde*.png`
5. Rename all `ConeheadZombie*.png` → `OrcWarrior*.png`
6. Rename all `BucketheadZombie*.png` → `OrcChieftain*.png`
7. Rename all `FlagZombie*.png` → `Troll*.png`
8. Rename all `NewspaperZombie*.png` → `Skeleton*.png`
9. Rename all `ZombieHead*.png` → `HordeHead*.png`
10. Rename all `BulletMystery*.png` → `MagicBoltMystery*.png`

### Phase 7: Rename Card Image Files
1. Rename `card_arcaneshooter.png` → `card_mage.png`
2. Rename `card_arcaneshooter_move.png` → `card_mage_move.png`
3. Rename `card_arcanerepeater.png` → `card_firemage.png`
4. Rename `card_arcanerepeater_move.png` → `card_firemage_move.png`
5. Rename `card_arcanetriple.png` → `card_arcanemage.png`

### Phase 8: Verification
1. Run `python main.py` to verify game loads
2. Verify level 1 loads correctly (check for no sprite loading errors)
3. Verify Mage, FireMage, ArcaneMage units work
4. Verify Horde enemies (Grunt, OrcWarrior, etc.) spawn correctly
5. Verify MagicBolt projectiles fire correctly
6. Play through level to completion to verify full game loop works
7. Check logs for any "unknown entity" or "missing sprite" errors

### Rollback Strategy
If issues occur, revert in reverse order:
```bash
# Step 1: Revert sprite file renames
git checkout HEAD -- resources/graphics/

# Step 2: Revert directory renames
git checkout HEAD -- resources/graphics/

# Step 3: Revert code changes
git checkout HEAD~1
```
