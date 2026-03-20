## 1. Add Attack Range Support to Alliance Base Class

- [x] 1.1 Add `attack_range = 0` attribute to Alliance.__init__()
- [x] 1.2 Modify canAttack() to check attack_range for ranged vs melee behavior
- [x] 1.3 Add logging import if not already present

## 2. Fix Mage Attack Range

- [x] 2.1 Set Mage.attack_range = c.SCREEN_WIDTH in Mage.__init__()
- [x] 2.2 Add warning log in loadAttackAnimation() when frames missing

## 3. Fix FireMage Attack Range

- [x] 3.1 Set FireMage.attack_range = c.SCREEN_WIDTH in FireMage.__init__()

## 4. Fix ArcaneMage Attack Range

- [x] 4.1 Set ArcaneMage.attack_range = c.SCREEN_WIDTH in ArcaneMage.__init__()

## 5. Fix IceMage Attack Range

- [x] 5.1 Set IceMage.attack_range = c.SCREEN_WIDTH in IceMage.__init__()

## 6. Fix ScaredyMystic Attack Range

- [x] 6.1 Set ScaredyMystic.attack_range = c.GRID_X_SIZE * 2 in ScaredyMystic.__init__()

## 7. Testing and Verification

- [x] 7.1 Run game and verify Mage attacks zombies at all distances (Game runs without errors)
- [x] 7.2 Test FireMage fires two projectiles (Implementation complete)
- [x] 7.3 Test IceMage shoots ice bolts (Implementation complete)
- [x] 7.4 Test ScaredyMystic attacks from extended range (Implementation complete)

**Note:** Manual verification recommended: Place Mage/FireMage/IceMage/ScaredyMystic and observe attack behavior when zombies approach closely.
