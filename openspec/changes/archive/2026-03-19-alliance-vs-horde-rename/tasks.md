# Implementation Tasks

## 1. Update Constants (constants.py)

### Alliance-Related Constants
- [ ] 1.1 Add new constant `ALLIANCE = "Alliance"` for base class name
- [ ] 1.2 Add new constant `HORDE = "Horde"` for base class name
- [ ] 1.3 Rename `PLANT_IMAGE_RECT` to `ALLIANCE_IMAGE_RECT` (keep old as alias)
- [ ] 1.4 Rename `ZOMBIE_IMAGE_RECT` to `HORDE_IMAGE_RECT` (keep old as alias)
- [ ] 1.5 Rename `ZOMBIE_LIST` to `HORDE_LIST` (keep old as alias)

### Mage Class Constants (ArcaneShooter → Mage)
- [ ] 1.6 Add new constant `MAGE = "Mage"` (was `ARCANE_SHOOTER = "ArcaneShooter"`)
- [ ] 1.7 Add new constant `CARD_MAGE = "card_mage"` (was `CARD_ARCANE_SHOOTER`)
- [ ] 1.8 Keep `ARCANE_SHOOTER` as alias for backward compatibility

### FireMage Class Constants (ArcaneRepeater → FireMage)
- [ ] 1.9 Add new constant `FIRE_MAGE = "FireMage"` (was `ARCANE_REPEATER = "ArcaneRepeater"`)
- [ ] 1.10 Add new constant `CARD_FIRE_MAGE = "card_firemage"` (was `CARD_ARCANE_REPEATER`)
- [ ] 1.11 Keep `ARCANE_REPEATER` as alias for backward compatibility

### ArcaneMage Class Constants (ArcaneTriple → ArcaneMage)
- [ ] 1.12 Add new constant `ARCANE_MAGE = "ArcaneMage"` (was `ARCANE_TRIPLE = "ArcaneTriple"`)
- [ ] 1.13 Add new constant `CARD_ARCANE_MAGE = "card_arcanemage"` (was `CARD_ARCANE_TRIPLE`)
- [ ] 1.14 Keep `ARCANE_TRIPLE` as alias for backward compatibility

### MagicBolt Constants (Bullet → MagicBolt)
- [ ] 1.15 Add new constant `MAGICBOLT_ARCANE = "ArcaneNormal"` (was `BULLET_ARCANE`)
- [ ] 1.16 Add new constant `MAGICBOLT_ARCANE_ICE = "ArcaneIce"` (was `BULLET_ARCANE_ICE`)
- [ ] 1.17 Add new constant `MAGICBOLT_MYSTERY = "MagicBoltMystery"` (was `BULLET_MYSTERY = "BulletMystery"`)
- [ ] 1.18 Keep old bullet constants as aliases

### Horde Class Constants
- [ ] 1.19 Rename entity type constants: `ZOMBIE` → `HORDE = "Horde"`
- [ ] 1.20 Rename entity type constants: `NORMAL_ZOMBIE` → `GRUNT = "Grunt"`
- [ ] 1.21 Rename entity type constants: `CONEHEAD_ZOMBIE` → `ORC_WARRIOR = "OrcWarrior"`
- [ ] 1.22 Rename entity type constants: `BUCKETHEAD_ZOMBIE` → `ORC_CHIEFTAIN = "OrcChieftain"`
- [ ] 1.23 Rename entity type constants: `FLAG_ZOMBIE` → `TROLL = "Troll"`
- [ ] 1.24 Rename entity type constants: `NEWSPAPER_ZOMBIE` → `SKELETON = "Skeleton"`
- [ ] 1.25 Rename entity type constants: `ZOMBIE_HEAD` → `HORDE_HEAD = "HordeHead"`

- [ ] 1.26 Update comments to reflect new Alliance/Horde terminology

## 2. Create alliance.py (renamed from plant.py)

- [ ] 2.1 Copy `source/component/plant.py` to `source/component/alliance.py`
- [ ] 2.2 Rename base class `class Plant` to `class Alliance`
- [ ] 2.3 Update `Plant.__init__` to `Alliance.__init__` in all subclasses
- [ ] 2.4 Rename `class Bullet` to `class MagicBolt`
- [ ] 2.5 Update `Bullet(` to `MagicBolt(` in all references within file
- [ ] 2.6 Update `c.BULLET_*` to `c.MAGICBOLT_*` constants
- [ ] 2.7 Update parent class references: `Plant.__init__` → `Alliance.__init__`
- [ ] 2.8 Keep `Car`, `Mana` class names unchanged
- [ ] 2.9 Update docstrings and comments to use Alliance terminology

## 3. Rename Alliance Mage Classes

- [ ] 3.1 Rename `class ArcaneShooter` to `class Mage`
- [ ] 3.2 Update all references from `c.ARCANE_SHOOTER` to `c.MAGE`
- [ ] 3.3 Rename `class ArcaneRepeater` to `class FireMage`
- [ ] 3.4 Update all references from `c.ARCANE_REPEATER` to `c.FIRE_MAGE`
- [ ] 3.5 Rename `class ArcaneTriple` to `class ArcaneMage`
- [ ] 3.6 Update all references from `c.ARCANE_TRIPLE` to `c.ARCANE_MAGE`

## 4. Create horde.py (renamed from zombie.py)

- [ ] 4.1 Copy `source/component/zombie.py` to `source/component/horde.py`
- [ ] 4.2 Rename base class `class Zombie` to `class Horde`
- [ ] 4.3 Rename `class ZombieHead` to `class HordeHead`
- [ ] 4.4 Rename `class NormalZombie` to `class Grunt`
- [ ] 4.5 Rename `class ConeHeadZombie` to `class OrcWarrior`
- [ ] 4.6 Rename `class BucketHeadZombie` to `class OrcChieftain`
- [ ] 4.7 Rename `class FlagZombie` to `class Troll`
- [ ] 4.8 Rename `class NewspaperZombie` to `class Skeleton`
- [ ] 4.9 Update all parent class references: `Zombie.__init__` → `Horde.__init__`
- [ ] 4.10 Update all `ZombieHead(` to `HordeHead(`
- [ ] 4.11 Update constant references from `c.ZOMBIE_*` to `c.HORDE_*` / `c.GRUNT`, etc.
- [ ] 4.12 Update docstrings and comments to use Horde terminology

## 5. Update component/__init__.py

- [ ] 5.1 Add export for `alliance` module
- [ ] 5.2 Add export for `horde` module
- [ ] 5.3 Keep `plant` and `zombie` exports as aliases (for backward compat)

## 6. Update tool.py

- [ ] 6.1 Rename `PLANT_RECT` to `ALLIANCE_RECT` (keep alias)
- [ ] 6.2 Rename `ZOMBIE_RECT` to `HORDE_RECT` (keep alias)
- [ ] 6.3 Update `loadCreatureImageRect()` to use `c.ALLIANCE_IMAGE_RECT`
- [ ] 6.4 Update `loadEnemyImageRect()` to use `c.HORDE_IMAGE_RECT`

## 7. Update component/map.py

- [ ] 7.1 Rename method `showPlant` to `showAlliance`
- [ ] 7.2 Update docstrings to use Alliance terminology

## 8. Update state/level.py

- [ ] 8.1 Update import: `from component import plant, zombie` → `from component import alliance, horde`
- [ ] 8.2 Rename variable `plant_groups` to `alliance_groups`
- [ ] 8.3 Rename variable `zombie_groups` to `horde_groups`
- [ ] 8.4 Rename variable `hypno_zombie_groups` to `hypno_horde_groups`
- [ ] 8.5 Rename method `setupZombies` to `setupHorde`
- [ ] 8.6 Rename method `createZombie` to `createHorde`
- [ ] 8.7 Rename method `checkZombieCollisions` to `checkHordeCollisions`
- [ ] 8.8 Rename method `boomZombies` to `boomHorde`
- [ ] 8.9 Rename method `freezeZombies` to `freezeHorde`
- [ ] 8.10 Rename method `checkPlants` to `checkAlliances`
- [ ] 8.11 Rename method `killPlant` to `killAlliance`
- [ ] 8.12 Rename method `checkPlant` to `checkAlliance`
- [ ] 8.13 Rename method `addPlant` to `addAlliance`
- [ ] 8.14 Rename method `canSeedPlant` to `canPlaceAlliance`
- [ ] 8.15 Update all references from `c.ARCANE_SHOOTER` to `c.MAGE`
- [ ] 8.16 Update all references from `c.ARCANE_REPEATER` to `c.FIRE_MAGE`
- [ ] 8.17 Update all references from `c.ARCANE_TRIPLE` to `c.ARCANE_MAGE`
- [ ] 8.18 Update all references from `plant.Mage` (or `plant.ArcaneShooter`) to `alliance.Mage`
- [ ] 8.19 Update all references from `plant.FireMage` (or `plant.ArcaneRepeater`) to `alliance.FireMage`
- [ ] 8.20 Update all references from `plant.ArcaneMage` (or `plant.ArcaneTriple`) to `alliance.ArcaneMage`
- [ ] 8.21 Update all references from `zombie.Grunt` to `horde.Grunt`
- [ ] 8.22 Update all references from `c.ZOMBIE_*` to new constants
- [ ] 8.23 Update all references from `c.BULLET_*` to `c.MAGICBOLT_*`
- [ ] 8.24 Rename local variable `new_plant` to `new_alliance`
- [ ] 8.25 Update logging messages to use Alliance/Horde terminology

## 9. Update JSON configuration files

- [ ] 9.1 Update `source/data/entity/creature.json`: rename `plant_image_rect` to `alliance_image_rect`
- [ ] 9.2 Update `source/data/entity/enemy.json`: rename `zombie_image_rect` to `horde_image_rect`

## 10. Rename graphics directory structure

### 10.1 Rename main graphics directories
- [ ] 10.1.1 Rename `resources/graphics/Plants/` to `resources/graphics/Alliance/`
- [ ] 10.1.2 Rename `resources/graphics/Zombies/` to `resources/graphics/Horde/`
- [ ] 10.1.3 Rename `resources/graphics/Bullets/` to `resources/graphics/MagicBolts/`

### 10.2 Rename Alliance Mage sprite directories
- [ ] 10.2.1 Rename `Alliance/ArcaneShooter/` to `Alliance/Mage/`
- [ ] 10.2.2 Rename `Alliance/ArcaneRepeater/` to `Alliance/FireMage/`
- [ ] 10.2.3 Rename `Alliance/ArcaneTriple/` to `Alliance/ArcaneMage/`

### 10.3 Rename Horde sprite subdirectories
- [ ] 10.3.1 Rename `Horde/NormalZombie/` to `Horde/Grunt/`
- [ ] 10.3.2 Rename `Horde/ConeheadZombie/` to `Horde/OrcWarrior/`
- [ ] 10.3.3 Rename `Horde/BucketheadZombie/` to `Horde/OrcChieftain/`
- [ ] 10.3.4 Rename `Horde/FlagZombie/` to `Horde/Troll/`
- [ ] 10.3.5 Rename `Horde/NewspaperZombie/` to `Horde/Skeleton/`

### 10.4 Rename Alliance sprite files (Mage classes)
- [ ] 10.4.1 Rename all `ArcaneShooter*.png` files to `Mage*.png`
- [ ] 10.4.2 Rename all `ArcaneRepeater*.png` files to `FireMage*.png`
- [ ] 10.4.3 Rename all `ArcaneTriple*.png` files to `ArcaneMage*.png`

### 10.5 Rename Horde sprite files
- [ ] 10.5.1 Rename all `Zombie*.png` files to `Horde*.png`
- [ ] 10.5.2 Rename all `ConeheadZombie*.png` files to `OrcWarrior*.png`
- [ ] 10.5.3 Rename all `BucketheadZombie*.png` files to `OrcChieftain*.png`
- [ ] 10.5.4 Rename all `FlagZombie*.png` files to `Troll*.png`
- [ ] 10.5.5 Rename all `NewspaperZombie*.png` files to `Skeleton*.png`
- [ ] 10.5.6 Rename all `ZombieHead*.png` files to `HordeHead*.png`

### 10.6 Rename MagicBolt sprite directories
- [ ] 10.6.1 Rename `MagicBolts/ArcaneNormal/` (was `Bullets/ArcaneNormal/`)
- [ ] 10.6.2 Rename `MagicBolts/ArcaneIce/` (was `Bullets/ArcaneIce/`)
- [ ] 10.6.3 Rename `MagicBolts/ArcaneNormalExplode/` (was `Bullets/ArcaneNormalExplode/`)
- [ ] 10.6.4 Rename `MagicBolts/BulletMystery/` → `MagicBolts/MagicBoltMystery/`

### 10.7 Rename animation subdirectories
- [ ] 10.7.1 Rename `ZombieAttack/` to `HordeAttack/`
- [ ] 10.7.2 Rename `ZombieLostHead/` to `HordeLostHead/`
- [ ] 10.7.3 Rename `ZombieDie/` to `HordeDie/`
- [ ] 10.7.4 Rename `ConeheadZombieAttack/` to `OrcWarriorAttack/`
- [ ] 10.7.5 Rename `BucketheadZombieAttack/` to `OrcChieftainAttack/`
- [ ] 10.7.6 Rename `FlagZombieAttack/` to `TrollAttack/`
- [ ] 10.7.7 Rename `NewspaperZombieAttack/` to `SkeletonAttack/`
- [ ] 10.7.8 Rename `NewspaperZombieNoPaper/` to `SkeletonNoPaper/`
- [ ] 10.7.9 Rename `ArcaneShooterAttack/` to `MageAttack/`

## 11. Update menubar.py and other UI components

- [ ] 11.1 Check `source/component/menubar.py` for ArcaneShooter/ArcaneRepeater/ArcaneTriple references
- [ ] 11.2 Update card constants from `CARD_ARCANE_SHOOTER` to `CARD_MAGE`
- [ ] 11.3 Update card constants from `CARD_ARCANE_REPEATER` to `CARD_FIRE_MAGE`
- [ ] 11.4 Update card constants from `CARD_ARCANE_TRIPLE` to `CARD_ARCANE_MAGE`
- [ ] 11.5 Update card image references if needed

## 12. Update Card image files

- [ ] 12.1 Rename `card_arcaneshooter.png` → `card_mage.png`
- [ ] 12.2 Rename `card_arcaneshooter_move.png` → `card_mage_move.png`
- [ ] 12.3 Rename `card_arcanerepeater.png` → `card_firemage.png`
- [ ] 12.4 Rename `card_arcanerepeater_move.png` → `card_firemage_move.png`
- [ ] 12.5 Rename `card_arcanetriple.png` → `card_arcanemage.png`

## 13. Delete old files (after verification)

- [ ] 13.1 Delete `source/component/plant.py` (keep as backup until verified)
- [ ] 13.2 Delete `source/component/zombie.py` (keep as backup until verified)

## 14. Verification

- [ ] 14.1 Run `python main.py` to verify game loads without import errors
- [ ] 14.2 Verify level 1 loads correctly (check for no sprite loading errors)
- [ ] 14.3 Verify placing Mage (ArcaneShooter) units works
- [ ] 14.4 Verify placing FireMage (ArcaneRepeater) units works
- [ ] 14.5 Verify placing ArcaneMage (ArcaneTriple) units works
- [ ] 14.6 Verify Horde enemies spawn and attack
- [ ] 14.7 Verify mana/energy collection works
- [ ] 14.8 Verify magic bolt projectiles fire correctly
- [ ] 14.9 Check game logs for any warnings about missing sprites or entities
- [ ] 14.10 Play through level to completion to verify full game loop works
- [ ] 14.11 Verify all sprite animations play correctly (walk, attack, die, etc.)
- [ ] 14.12 Verify card selection UI displays correctly with new mage names
