# Proposal: Alliance vs Horde Theme Refactoring

## Summary

Rename all game entities from Plant/Zombie to Alliance/Horde to transform the game into a "World of Warcraft" themed tower defense experience, including both code and graphics resources.

## Problem Statement

The game "Guardian Magic World" (守护魔法世界) is currently themed as a generic fantasy tower defense game. While plants are already named as "Magic Creatures" (魔法生物), the underlying class names `Plant` and `Zombie` do not reflect the intended WoW alliance-vs-horde narrative. Additionally, the graphics folder structure uses `Plants/`, `Zombies/`, and `Bullets/` directories that don't match the intended theme. This naming inconsistency makes the codebase harder to understand and maintain.

## Proposed Solution

Rename all Plant-related entities to Alliance (联盟) and all Zombie-related entities to Horde (部落):

| Current | New | Description |
|---------|-----|-------------|
| `Plant` | `Alliance` | Base class for defending units |
| `Zombie` | `Horde` | Base class for attacking enemies |
| `plant.py` | `alliance.py` | Alliance unit definitions |
| `zombie.py` | `horde.py` | Horde enemy definitions |
| `c.PLANT_*` | `c.ALLIANCE_*` | Alliance-related constants |
| `c.ZOMBIE_*` | `c.HORDE_*` | Horde-related constants |
| `resources/graphics/Plants/` | `resources/graphics/Alliance/` | Alliance sprite directory |
| `resources/graphics/Zombies/` | `resources/graphics/Horde/` | Horde sprite directory |
| `resources/graphics/Bullets/` | `resources/graphics/MagicBolts/` | Magic bolt sprite directory |

## Scope

### Code Files to Rename
1. `source/component/plant.py` → `source/component/alliance.py`
2. `source/component/zombie.py` → `source/component/horde.py`

### Code Files to Modify
1. `source/constants.py` - Rename all Plant/Zombie constants
2. `source/state/level.py` - Update imports and references
3. `source/component/map.py` - Rename `showPlant()` to `showAlliance()`
4. `source/tool.py` - Update constant references (PLANT_IMAGE_RECT → ALLIANCE_IMAGE_RECT)
5. `source/data/entity/creature.json` - Update JSON keys
6. `source/data/entity/enemy.json` - Update JSON keys (zombie_image_rect → horde_image_rect)
7. `source/data/map/level_*.json` - Update entity references

### Graphics Directory Renaming

| Current Path | New Path | Description |
|--------------|----------|-------------|
| `resources/graphics/Plants/` | `resources/graphics/Alliance/` | Main Alliance sprite folder |
| `resources/graphics/Zombies/` | `resources/graphics/Horde/` | Main Horde sprite folder |
| `resources/graphics/Bullets/` | `resources/graphics/MagicBolts/` | Magic bolt sprites |

### Graphics Subdirectory Renaming (within Horde/)

| Current | New | Description |
|---------|-----|-------------|
| `Zombies/NormalZombie/` | `Horde/Grunt/` | Basic enemy sprites |
| `Zombies/ConeheadZombie/` | `Horde/OrcWarrior/` | Armored warrior sprites |
| `Zombies/BucketheadZombie/` | `Horde/OrcChieftain/` | Elite enemy sprites |
| `Zombies/FlagZombie/` | `Horde/Troll/` | Flag bearer sprites |
| `Zombies/NewspaperZombie/` | `Horde/Skeleton/` | Paper-protected enemy sprites |

### Graphics File Renaming (within Horde/)

| Current Filename Pattern | New Filename Pattern | Description |
|-------------------------|---------------------|-------------|
| `Zombie*.png` | `Horde*.png` | Base Horde sprites |
| `ZombieAttack*.png` | `HordeAttack*.png` | Attack animation frames |
| `ZombieDie*.png` | `HordeDie*.png` | Death animation frames |
| `ConeheadZombie*.png` | `OrcWarrior*.png` | Warrior sprites |
| `BucketheadZombie*.png` | `OrcChieftain*.png` | Chieftain sprites |
| `FlagZombie*.png` | `Troll*.png` | Troll sprites |
| `NewspaperZombie*.png` | `Skeleton*.png` | Skeleton sprites |
| `ZombieHead*.png` | `HordeHead*.png` | Head projectile sprites |

### Class Renaming

**Alliance Units (26 classes in plant.py):**
| Current Class | New Class | Notes |
|--------------|-----------|-------|
| `Plant` | `Alliance` | Base class |
| `Mana` | `Mana` | No change |
| `Bullet` | `MagicBolt` | Fantasy projectile name |
| `Car` | `Car` | No change |
| `ArcaneShooter` | `Mage` | Primary ranged attacker |
| `ArcaneRepeater` | `FireMage` | Double-fire mage |
| `ArcaneTriple` | `ArcaneMage` | Triple-fire mage |
| `MysticFlower` | `MysticFlower` | No change |
| `Chomper` | `Chomper` | No change |
| `PuffMystery` | `PuffMystery` | No change |
| `IceMage` | `IceMage` | No change |
| `StoneGolem` | `StoneGolem` | No change |
| `FireBlast` | `FireBlast` | No change |
| `ThornBush` | `ThornBush` | No change |
| `LavaBurst` | `LavaBurst` | No change |
| `MineTrap` | `MineTrap` | No change |
| `SquashSpirit` | `SquashSpirit` | No change |
| `Spikeweed` | `Spikeweed` | No change |
| `Jalapeno` | `Jalapeno` | No change |
| `ScaredyMystic` | `ScaredyMystic` | No change |
| `MysticShroom` | `MysticShroom` | No change |
| `TimeStopper` | `TimeStopper` | No change |
| `HypnoSphere` | `HypnoSphere` | No change |
| `GolemBowling` | `GolemBowling` | No change |
| `CrystalGuardian` | `CrystalGuardian` | No change |

**Horde Enemies (6 classes in zombie.py):**
| Current Class | New Class | Description |
|--------------|-----------|-------------|
| `Zombie` | `Horde` | Base class |
| `ZombieHead` | `HordeHead` | Head projectile |
| `NormalZombie` | `Grunt` | Basic melee infantry |
| `ConeHeadZombie` | `OrcWarrior` | Armored warrior |
| `BucketHeadZombie` | `OrcChieftain` | Elite heavy armor |
| `FlagZombie` | `Troll` | Flag bearer + regeneration |
| `NewspaperZombie` | `Skeleton` | Paper-thin defense |

### Constants Renaming

| Current Constant | New Constant | Description |
|-----------------|--------------|-------------|
| `BULLET_ARCANE` | `MAGICBOLT_ARCANE` | Arcane magic bolt |
| `BULLET_ARCANE_ICE` | `MAGICBOLT_ARCANE_ICE` | Ice arcane magic bolt |
| `BULLET_MYSTERY` | `MAGICBOLT_MYSTERY` | Mystery magic bolt |
| `ARCANE_SHOOTER` | `MAGE` | Primary mage |
| `ARCANE_REPEATER` | `FIRE_MAGE` | Double-fire mage |
| `ARCANE_TRIPLE` | `ARCANE_MAGE` | Triple-fire mage |
| `CARD_ARCANE_SHOOTER` | `CARD_MAGE` | Mage card |
| `CARD_ARCANE_REPEATER` | `CARD_FIRE_MAGE` | Fire Mage card |
| `CARD_ARCANE_TRIPLE` | `CARD_ARCANE_MAGE` | Arcane Mage card |

### Backward Compatibility

All existing backward compatibility aliases in `constants.py` will be removed or updated:
- `ARCANE_SHOOTER`, `PEASHOOTER`, etc. → Update to `MAGE`, etc.
- `ZOMBIE`, `NORMAL_ZOMBIE`, etc. → Update to `HORDE`, `GRUNT`

**Note**: Sprite keys in `tool.GFX` use constant values (e.g., `c.MAGE = "Mage"`), so sprite files must be renamed to match the new constant values.

## Benefits

1. **Theme Consistency**: Game narrative becomes "Alliance vs Horde" like World of Warcraft
2. **Cleaner Code**: No more `Plant` and `Zombie` terminology in a fantasy setting
3. **Maintainability**: Easier for developers to understand entity roles
4. **Documentation**: Game lore and documentation becomes more intuitive
5. **Graphics Organization**: Directory structure matches code naming convention

## Risks

1. **Breaking Changes**: Any external code depending on class names or folder paths will break
2. **File Path References**: Any hardcoded references to `Plants/` or `Zombies/` paths will fail
3. **Testing Required**: Full game testing needed after renaming (especially sprite loading)

## Out of Scope

- Creating new sprite images or graphics (only renaming existing ones)
- Modifying game mechanics or balance
- Updating README or documentation (can be done separately)

## Success Criteria

1. All `Plant` classes renamed to `Alliance*` (except Mana, MagicBolt, Car)
2. `Bullet` class renamed to `MagicBolt`
3. `ArcaneShooter` renamed to `Mage`
4. `ArcaneRepeater` renamed to `FireMage`
5. `ArcaneTriple` renamed to `ArcaneMage`
6. All `Zombie` classes renamed to `Horde*` (or themed variants)
7. All constants renamed consistently
8. Graphics directories renamed to match code
9. Sprite files renamed to match new constant values
10. Game runs without errors after refactoring
11. All sprite animations (walk, attack, die) play correctly
