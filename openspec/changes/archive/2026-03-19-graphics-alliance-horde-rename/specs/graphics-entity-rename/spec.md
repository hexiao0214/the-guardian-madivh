## ADDED Requirements

### Requirement: Top-level graphics directories follow Alliance/Horde naming

The system SHALL organize graphics resources into directories matching the Alliance/Horde theme:
- Alliance entities under `resources/graphics/Alliance/`
- Horde enemies under `resources/graphics/Horde/`
- Projectiles under `resources/graphics/MagicBolts/`

#### Scenario: Directory structure is themed
- **WHEN** examining the graphics directory structure
- **THEN** directories SHALL be named Alliance, Horde, and MagicBolts

#### Scenario: Cards directory uses themed names
- **WHEN** examining card image filenames
- **THEN** files SHALL use Alliance-themed naming (e.g., card_mage.png, card_firemage.png)

### Requirement: Alliance entity subdirectories match new class names

The system SHALL organize Alliance entity sprites in subdirectories matching their class names:
- Mage (was ArcaneShooter) sprites under `Alliance/Mage/`
- FireMage (was ArcaneRepeater) sprites under `Alliance/FireMage/`
- ArcaneMage (was ArcaneTriple) sprites under `Alliance/ArcaneMage/`

#### Scenario: Mage sprites renamed
- **WHEN** locating ArcaneShooter sprites
- **THEN** they SHALL be in `Alliance/Mage/` directory

#### Scenario: FireMage sprites renamed
- **WHEN** locating ArcaneRepeater sprites
- **THEN** they SHALL be in `Alliance/FireMage/` directory

#### Scenario: ArcaneMage sprites renamed
- **WHEN** locating ArcaneTriple sprites
- **THEN** they SHALL be in `Alliance/ArcaneMage/` directory

### Requirement: Horde entity subdirectories match new class names

The system SHALL organize Horde enemy sprites in subdirectories matching their class names:
- Grunt (was NormalZombie) sprites under `Horde/Grunt/`
- OrcWarrior (was ConeheadZombie) sprites under `Horde/OrcWarrior/`
- OrcChieftain (was BucketheadZombie) sprites under `Horde/OrcChieftain/`
- Troll (was FlagZombie) sprites under `Horde/Troll/`
- Skeleton (was NewspaperZombie) sprites under `Horde/Skeleton/`

#### Scenario: Grunt sprites renamed
- **WHEN** locating NormalZombie sprites
- **THEN** they SHALL be in `Horde/Grunt/` directory

#### Scenario: OrcWarrior sprites renamed
- **WHEN** locating ConeheadZombie sprites
- **THEN** they SHALL be in `Horde/OrcWarrior/` directory

#### Scenario: OrcChieftain sprites renamed
- **WHEN** locating BucketheadZombie sprites
- **THEN** they SHALL be in `Horde/OrcChieftain/` directory

#### Scenario: Troll sprites renamed
- **WHEN** locating FlagZombie sprites
- **THEN** they SHALL be in `Horde/Troll/` directory

#### Scenario: Skeleton sprites renamed
- **WHEN** locating NewspaperZombie sprites
- **THEN** they SHALL be in `Horde/Skeleton/` directory

### Requirement: Horde sub-sprite directories match new sprite names

The system SHALL rename sprite animation subdirectories:
- `ZombieHead/` → `HordeHead/`
- `ZombieAttack/` → `HordeAttack/`
- `ZombieLostHead/` → `GruntLostHead/`
- `ConeheadZombieAttack/` → `OrcWarriorAttack/`
- `BucketheadZombieAttack/` → `OrcChieftainAttack/`
- `FlagZombieAttack/` → `TrollAttack/`
- `NewspaperZombieAttack/` → `SkeletonAttack/`
- `NewspaperZombieNoPaper/` → `SkeletonNoPaper/`

#### Scenario: Head sprites renamed
- **WHEN** locating head sprite directories
- **THEN** they SHALL be named `HordeHead/` not `ZombieHead/`

#### Scenario: Attack animation directories renamed
- **WHEN** locating attack animation directories for each enemy type
- **THEN** they SHALL use the new class name prefix (e.g., `OrcWarriorAttack/`)

### Requirement: MagicBolt projectile directories match new names

The system SHALL rename projectile sprite directories:
- `Bullets/ArcaneNormal/` stays as is (already correct)
- `Bullets/ArcaneIce/` stays as is (already correct)
- `Bullets/BulletMystery/` → `MagicBolts/MagicBoltMystery/`

#### Scenario: Mystery projectile renamed
- **WHEN** locating BulletMystery sprites
- **THEN** they SHALL be in `MagicBolts/MagicBoltMystery/` directory

### Requirement: Card image files match new card constants

The system SHALL rename card PNG files to match new card constants:
- `card_arcaneshooter.png` → `card_mage.png`
- `card_arcaneshooter_move.png` → `card_mage_move.png`
- `card_arcanerepeater.png` → `card_firemage.png`
- `card_arcanerepeater_move.png` → `card_firemage_move.png`
- `card_arcanetriple.png` → `card_arcanemage.png`

#### Scenario: Mage card images renamed
- **WHEN** locating ArcaneShooter card images
- **THEN** they SHALL be named `card_mage.png` and `card_mage_move.png`

#### Scenario: FireMage card images renamed
- **WHEN** locating ArcaneRepeater card images
- **THEN** they SHALL be named `card_firemage.png` and `card_firemage_move.png`

#### Scenario: ArcaneMage card images renamed
- **WHEN** locating ArcaneTriple card images
- **THEN** they SHALL be named `card_arcanemage.png`
