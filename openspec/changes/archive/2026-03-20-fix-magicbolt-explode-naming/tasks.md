## 1. Fix Explode Animation Names

- [x] 1.1 Update PeaNormalExplode → ArcaneNormalExplode in load_images()
- [x] 1.2 Update BulletMushRoomExplode → MagicBoltMysteryExplode in load_images()

## 2. Add Defensive Error Handling

- [x] 2.1 Add GFX existence check before loading frames
- [x] 2.2 Add logging for missing explode animations

## 3. Verify Fix

- [x] 3.1 Run game and verify no GFX errors
- [x] 3.2 Verify Mage attacks work correctly
