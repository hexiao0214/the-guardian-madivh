## 1. Top-Level Directory Renames

- [ ] 1.1 Rename `resources/graphics/Plants/` → `resources/graphics/Alliance/`
- [ ] 1.2 Rename `resources/graphics/Zombies/` → `resources/graphics/Horde/`
- [ ] 1.3 Rename `resources/graphics/Bullets/` → `resources/graphics/MagicBolts/`

## 2. Alliance Subdirectory Renames (within Alliance/)

- [ ] 2.1 Rename `Alliance/ArcaneShooter/` → `Alliance/Mage/`
- [ ] 2.2 Rename `Alliance/ArcaneRepeater/` → `Alliance/FireMage/`
- [ ] 2.3 Rename `Alliance/ArcaneTriple/` → `Alliance/ArcaneMage/`

## 3. Horde Subdirectory Renames (within Horde/)

- [ ] 3.1 Rename `Horde/NormalZombie/` → `Horde/Grunt/`
- [ ] 3.2 Rename `Horde/ConeheadZombie/` → `Horde/OrcWarrior/`
- [ ] 3.3 Rename `Horde/BucketheadZombie/` → `Horde/OrcChieftain/`
- [ ] 3.4 Rename `Horde/FlagZombie/` → `Horde/Troll/`
- [ ] 3.5 Rename `Horde/NewspaperZombie/` → `Horde/Skeleton/`

## 4. Horde Sprite Animation Directory Renames

- [ ] 4.1 Rename `Horde/Grunt/ZombieHead/` → `Horde/Grunt/HordeHead/`
- [ ] 4.2 Rename `Horde/Grunt/ZombieAttack/` → `Horde/Grunt/HordeAttack/`
- [ ] 4.3 Rename `Horde/Grunt/ZombieLostHead/` → `Horde/Grunt/GruntLostHead/`
- [ ] 4.4 Rename `Horde/Grunt/ZombieLostHeadAttack/` → `Horde/Grunt/GruntLostHeadAttack/`
- [ ] 4.5 Rename `Horde/Grunt/ZombieDie/` → `Horde/Grunt/GruntDie/`
- [ ] 4.6 Rename `Horde/OrcWarrior/ConeheadZombieAttack/` → `Horde/OrcWarrior/OrcWarriorAttack/`
- [ ] 4.7 Rename `Horde/OrcChieftain/BucketheadZombieAttack/` → `Horde/OrcChieftain/OrcChieftainAttack/`
- [ ] 4.8 Rename `Horde/Troll/FlagZombieAttack/` → `Horde/Troll/TrollAttack/`
- [ ] 4.9 Rename `Horde/Skeleton/NewspaperZombieAttack/` → `Horde/Skeleton/SkeletonAttack/`
- [ ] 4.10 Rename `Horde/Skeleton/NewspaperZombieNoPaper/` → `Horde/Skeleton/SkeletonNoPaper/`
- [ ] 4.11 Rename `Horde/Skeleton/NewspaperZombieLostHead/` → `Horde/Skeleton/SkeletonLostHead/`
- [ ] 4.12 Rename `Horde/Skeleton/NewspaperZombieLostHeadAttack/` → `Horde/Skeleton/SkeletonLostHeadAttack/`
- [ ] 4.13 Rename `Horde/Skeleton/NewspaperZombieDie/` → `Horde/Skeleton/SkeletonDie/`

## 5. MagicBolts Subdirectory Renames

- [ ] 5.1 Rename `MagicBolts/BulletMystery/` → `MagicBolts/MagicBoltMystery/`
- [ ] 5.2 Rename `MagicBolts/BulletMysteryExplode/` → `MagicBolts/MagicBoltMysteryExplode/`

## 6. Card Image File Renames

- [ ] 6.1 Rename `Cards/card_arcaneshooter.png` → `Cards/card_mage.png`
- [ ] 6.2 Rename `Cards/card_arcaneshooter_move.png` → `Cards/card_mage_move.png`
- [ ] 6.3 Rename `Cards/card_arcanerepeater.png` → `Cards/card_firemage.png`
- [ ] 6.4 Rename `Cards/card_arcanerepeater_move.png` → `Cards/card_firemage_move.png`
- [ ] 6.5 Rename `Cards/card_arcanetriple.png` → `Cards/card_arcanemage.png`

## 7. Verification

- [ ] 7.1 Run `python -c "from source import tool; print(len(tool.GFX))"` to verify sprite loading
- [ ] 7.2 Run game with `python main.py` and verify no sprite loading errors
- [ ] 7.3 Verify all expected sprites are loaded (105 resources)
