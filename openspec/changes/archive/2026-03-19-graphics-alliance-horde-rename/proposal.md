# Why

The code has already been refactored to use Alliance/Horde naming (Plant→Alliance, Zombie→Horde, etc.), but the graphics directory structure still uses the old names (Plants/, Zombies/, Bullets/). This inconsistency between code and file system makes the codebase harder to navigate and maintain. Renaming graphics directories to match the new Alliance/Horde terminology completes the theme transformation.

# What Changes

- Rename `resources/graphics/Plants/` → `resources/graphics/Alliance/`
- Rename `resources/graphics/Zombies/` → `resources/graphics/Horde/`
- Rename `resources/graphics/Bullets/` → `resources/graphics/MagicBolts/`
- Rename entity subdirectories to match new class names (e.g., ArcaneShooter→Mage)
- Rename sprite files within directories to match new sprite name constants
- Update Cards/ directory filenames to match new card constants

# Capabilities

## New Capabilities

- `graphics-entity-rename`: Documentation of the complete sprite directory renaming scheme

## Modified Capabilities

- None - no requirement changes, purely implementation/file renaming

# Impact

**Directories to rename:**
- `resources/graphics/Plants/` → `resources/graphics/Alliance/`
- `resources/graphics/Zombies/` → `resources/graphics/Horde/`
- `resources/graphics/Bullets/` → `resources/graphics/MagicBolts/`

**Subdirectories to rename:**
- `Alliance/ArcaneShooter/` → `Alliance/Mage/`
- `Alliance/ArcaneRepeater/` → `Alliance/FireMage/`
- `Alliance/ArcaneTriple/` → `Alliance/ArcaneMage/`
- `Horde/NormalZombie/` → `Horde/Grunt/`
- `Horde/ConeheadZombie/` → `Horde/OrcWarrior/`
- `Horde/BucketheadZombie/` → `Horde/OrcChieftain/`
- `Horde/FlagZombie/` → `Horde/Troll/`
- `Horde/NewspaperZombie/` → `Horde/Skeleton/`
- `Horde/NormalZombie/ZombieHead/` → `Horde/Grunt/HordeHead/`
- `MagicBolts/BulletMystery/` → `MagicBolts/MagicBoltMystery/`

**Sprite files to rename:**
- Cards/ directory PNG files to match new card constants

**No code changes required** - sprite loading uses the tool.GFX dictionary with keys matching constant values, which already use the new names.
