## ADDED Requirements

### Requirement: Alliance class hierarchy replaces Plant class hierarchy
The system SHALL rename all Plant-related classes to Alliance equivalents to support the Alliance vs Horde game theme.

#### Scenario: Base Plant class renamed to Alliance
- **WHEN** the game code references the base defensive unit class
- **THEN** the class SHALL be named `Alliance` instead of `Plant`
- **AND** the base class SHALL inherit from `pg.sprite.Sprite` like the original Plant class
- **AND** all existing functionality (health, state machine, animation) SHALL be preserved

#### Scenario: MagicBolt class renamed from Bullet
- **WHEN** the game code references projectile/munition classes
- **THEN** the class SHALL be named `MagicBolt` instead of `Bullet`
- **AND** all existing projectile functionality SHALL be preserved

#### Scenario: Mage class renamed from ArcaneShooter
- **WHEN** the game code references the primary ranged attacker
- **THEN** the class SHALL be named `Mage` instead of `ArcaneShooter`
- **AND** all existing shooting functionality SHALL be preserved

#### Scenario: FireMage class renamed from ArcaneRepeater
- **WHEN** the game code references the double-fire mage
- **THEN** the class SHALL be named `FireMage` instead of `ArcaneRepeater`
- **AND** all existing double-fire functionality SHALL be preserved

#### Scenario: ArcaneMage class renamed from ArcaneTriple
- **WHEN** the game code references the triple-fire mage
- **THEN** the class SHALL be named `ArcaneMage` instead of `ArcaneTriple`
- **AND** all existing triple-fire functionality SHALL be preserved

#### Scenario: Helper classes remain unchanged
- **WHEN** the game code references `Car` and `Mana` classes
- **THEN** these classes SHALL keep their original names as they fit the fantasy theme

---

### Requirement: Horde class hierarchy replaces Zombie class hierarchy
The system SHALL rename all Zombie-related classes to Horde equivalents to support the Alliance vs Horde game theme.

#### Scenario: Base Zombie class renamed to Horde
- **WHEN** the game code references the base attacking enemy class
- **THEN** the class SHALL be named `Horde` instead of `Zombie`
- **AND** the base class SHALL inherit from `pg.sprite.Sprite` like the original Zombie class
- **AND** all existing functionality (health, walking, attacking) SHALL be preserved

#### Scenario: NormalZombie renamed to Grunt
- **WHEN** the game code references the basic enemy type
- **THEN** the class SHALL be named `Grunt` instead of `NormalZombie`
- **AND** all existing enemy behavior SHALL be preserved

#### Scenario: ConeHeadZombie renamed to OrcWarrior
- **WHEN** the game code references the armored basic enemy
- **THEN** the class SHALL be named `OrcWarrior` instead of `ConeHeadZombie`
- **AND** the helmet/armor mechanic SHALL be preserved

#### Scenario: BucketHeadZombie renamed to OrcChieftain
- **WHEN** the game code references the heavy armored enemy
- **THEN** the class SHALL be named `OrcChieftain` instead of `BucketHeadZombie`
- **AND** the high health/armor mechanic SHALL be preserved

#### Scenario: FlagZombie renamed to Troll
- **WHEN** the game code references the flag-bearing enemy
- **THEN** the class SHALL be named `Troll` instead of `FlagZombie`
- **AND** the regeneration mechanic SHALL be preserved

#### Scenario: NewspaperZombie renamed to Skeleton
- **WHEN** the game code references the paper-protected enemy
- **THEN** the class SHALL be named `Skeleton` instead of `NewspaperZombie`
- **AND** the paper defense mechanic SHALL be preserved

#### Scenario: ZombieHead renamed to HordeHead
- **WHEN** the game code references the enemy head projectile
- **THEN** the class SHALL be named `HordeHead` instead of `ZombieHead`
- **AND** the death animation behavior SHALL be preserved

---

### Requirement: Constants namespace updated
The system SHALL rename all Plant-related, Bullet-related, and Zombie-related constants to Alliance, MagicBolt, and Horde equivalents.

#### Scenario: ArcaneShooter constant renamed to Mage
- **WHEN** the game code references the primary mage constant
- **THEN** the constant SHALL be named `MAGE = "Mage"` instead of `ARCANE_SHOOTER = "ArcaneShooter"`

#### Scenario: ArcaneRepeater constant renamed to FireMage
- **WHEN** the game code references the fire mage constant
- **THEN** the constant SHALL be named `FIRE_MAGE = "FireMage"` instead of `ARCANE_REPEATER = "ArcaneRepeater"`

#### Scenario: ArcaneTriple constant renamed to ArcaneMage
- **WHEN** the game code references the arcane mage constant
- **THEN** the constant SHALL be named `ARCANE_MAGE = "ArcaneMage"` instead of `ARCANE_TRIPLE = "ArcaneTriple"`

#### Scenario: Bullet constants renamed to MagicBolt
- **WHEN** the game code references bullet-related constants
- **THEN** the constants SHALL be renamed: `MAGICBOLT_ARCANE`, `MAGICBOLT_ARCANE_ICE`, `MAGICBOLT_MYSTERY`

#### Scenario: Zombie constants renamed to Horde equivalents
- **WHEN** the game code references zombie-related constants
- **THEN** the constants SHALL be renamed to `HORDE`, `GRUNT`, `ORC_WARRIOR`, `ORC_CHIEFTAIN`, `TROLL`, `SKELETON`

#### Scenario: PLANT_IMAGE_RECT renamed to ALLIANCE_IMAGE_RECT
- **WHEN** the game code references the image rectangle lookup key
- **THEN** the constant SHALL be named `ALLIANCE_IMAGE_RECT` instead of `PLANT_IMAGE_RECT`

#### Scenario: ZOMBIE_IMAGE_RECT renamed to HORDE_IMAGE_RECT
- **WHEN** the game code references the enemy image rectangle lookup key
- **THEN** the constant SHALL be named `HORDE_IMAGE_RECT` instead of `ZOMBIE_IMAGE_RECT`

#### Scenario: ZOMBIE_LIST renamed to HORDE_LIST
- **WHEN** the game code references the enemy spawn list key in level data
- **THEN** the constant SHALL be named `HORDE_LIST` instead of `ZOMBIE_LIST`

---

### Requirement: Graphics directory structure renamed
The system SHALL rename the graphics directory structure to match the new Alliance/Horde/MagicBolt naming convention.

#### Scenario: Plants directory renamed to Alliance
- **WHEN** the filesystem is accessed for Alliance unit sprites
- **THEN** the directory SHALL be `resources/graphics/Alliance/` instead of `resources/graphics/Plants/`

#### Scenario: Zombies directory renamed to Horde
- **WHEN** the filesystem is accessed for Horde enemy sprites
- **THEN** the directory SHALL be `resources/graphics/Horde/` instead of `resources/graphics/Zombies/`

#### Scenario: Bullets directory renamed to MagicBolts
- **WHEN** the filesystem is accessed for projectile sprites
- **THEN** the directory SHALL be `resources/graphics/MagicBolts/` instead of `resources/graphics/Bullets/`

#### Scenario: ArcaneShooter sprites renamed to Mage
- **WHEN** the filesystem is accessed for Mage sprites
- **THEN** the directory SHALL be `Alliance/Mage/` instead of `Alliance/ArcaneShooter/`
- **AND** all sprite files SHALL be renamed from `ArcaneShooter*.png` to `Mage*.png`

#### Scenario: ArcaneRepeater sprites renamed to FireMage
- **WHEN** the filesystem is accessed for FireMage sprites
- **THEN** the directory SHALL be `Alliance/FireMage/` instead of `Alliance/ArcaneRepeater/`
- **AND** all sprite files SHALL be renamed from `ArcaneRepeater*.png` to `FireMage*.png`

#### Scenario: ArcaneTriple sprites renamed to ArcaneMage
- **WHEN** the filesystem is accessed for ArcaneMage sprites
- **THEN** the directory SHALL be `Alliance/ArcaneMage/` instead of `Alliance/ArcaneTriple/`
- **AND** all sprite files SHALL be renamed from `ArcaneTriple*.png` to `ArcaneMage*.png`

#### Scenario: NormalZombie sprites renamed to Grunt
- **WHEN** the filesystem is accessed for Grunt sprites
- **THEN** the directory SHALL be `Horde/Grunt/` instead of `Horde/NormalZombie/`
- **AND** all sprite files SHALL be renamed from `Zombie*.png` to `Horde*.png`

#### Scenario: ConeheadZombie sprites renamed to OrcWarrior
- **WHEN** the filesystem is accessed for OrcWarrior sprites
- **THEN** the directory SHALL be `Horde/OrcWarrior/` instead of `Horde/ConeheadZombie/`
- **AND** all sprite files SHALL be renamed from `ConeheadZombie*.png` to `OrcWarrior*.png`

#### Scenario: BucketheadZombie sprites renamed to OrcChieftain
- **WHEN** the filesystem is accessed for OrcChieftain sprites
- **THEN** the directory SHALL be `Horde/OrcChieftain/` instead of `Horde/BucketheadZombie/`
- **AND** all sprite files SHALL be renamed from `BucketheadZombie*.png` to `OrcChieftain*.png`

#### Scenario: FlagZombie sprites renamed to Troll
- **WHEN** the filesystem is accessed for Troll sprites
- **THEN** the directory SHALL be `Horde/Troll/` instead of `Horde/FlagZombie/`
- **AND** all sprite files SHALL be renamed from `FlagZombie*.png` to `Troll*.png`

#### Scenario: NewspaperZombie sprites renamed to Skeleton
- **WHEN** the filesystem is accessed for Skeleton sprites
- **THEN** the directory SHALL be `Horde/Skeleton/` instead of `Horde/NewspaperZombie/`
- **AND** all sprite files SHALL be renamed from `NewspaperZombie*.png` to `Skeleton*.png`

#### Scenario: ZombieHead sprites renamed to HordeHead
- **WHEN** the filesystem is accessed for head projectile sprites
- **THEN** the directory SHALL be `Horde/*/HordeHead/` instead of `Horde/*/ZombieHead/`
- **AND** all sprite files SHALL be renamed from `ZombieHead*.png` to `HordeHead*.png`

---

### Requirement: Sprite animation subdirectories renamed
The system SHALL rename animation subdirectories within Alliance and Horde sprite folders to match new entity names.

#### Scenario: ArcaneShooterAttack renamed to MageAttack
- **WHEN** accessing Mage attack animation frames
- **THEN** the subdirectory SHALL be named `MageAttack/` instead of `ArcaneShooterAttack/`

#### Scenario: ZombieAttack subdirectory renamed
- **WHEN** accessing Horde attack animation frames
- **THEN** the subdirectory SHALL be named `HordeAttack/` instead of `ZombieAttack/`

#### Scenario: ZombieLostHead subdirectory renamed
- **WHEN** accessing Horde lost-head animation frames
- **THEN** the subdirectory SHALL be named `HordeLostHead/` instead of `ZombieLostHead/`

#### Scenario: ZombieDie subdirectory renamed
- **WHEN** accessing Horde death animation frames
- **THEN** the subdirectory SHALL be named `HordeDie/` instead of `ZombieDie/`

---

### Requirement: Card image files renamed
The system SHALL rename card image files to match new class names.

#### Scenario: card_arcaneshooter renamed to card_mage
- **WHEN** the game loads card images
- **THEN** the file SHALL be `card_mage.png` instead of `card_arcaneshooter.png`

#### Scenario: card_arcanerepeater renamed to card_firemage
- **WHEN** the game loads card images
- **THEN** the file SHALL be `card_firemage.png` instead of `card_arcanerepeater.png`

#### Scenario: card_arcanetriple renamed to card_arcanemage
- **WHEN** the game loads card images
- **THEN** the file SHALL be `card_arcanemage.png` instead of `card_arcanetriple.png`

---

### Requirement: Backward compatibility
The system SHALL maintain backward compatibility during the transition period.

#### Scenario: Old constant aliases still work temporarily
- **WHEN** code references old constant names like `ARCANE_SHOOTER` or `BULLET_ARCANE`
- **THEN** these SHALL be aliased to the new constants until explicitly removed

#### Scenario: Sprite loading works with new directory structure
- **WHEN** the game loads sprite images
- **THEN** the `load_all_gfx()` function SHALL find sprites in the new `Alliance/`, `Horde/`, and `MagicBolts/` directories
- **AND** all sprite animation sequences SHALL continue to work correctly

---

### Requirement: Import statements updated
The system SHALL update all import statements to use the new module names.

#### Scenario: level.py imports new module names
- **WHEN** level.py is loaded
- **THEN** it SHALL import `from component import alliance, horde` instead of `from component import plant, zombie`

#### Scenario: component/__init__.py exports new names
- **WHEN** component package is imported
- **THEN** it SHALL export `alliance` and `horde` modules instead of `plant` and `zombie`
