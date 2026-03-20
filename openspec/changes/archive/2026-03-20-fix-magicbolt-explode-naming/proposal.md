# Proposal: Fix MagicBolt Explode Naming Mismatch

## Why

Mage (ArcaneShooter) cannot attack properly because the MagicBolt projectile's explode animation naming doesn't match the actual graphics resources. During the Alliance/Horde rename, some hardcoded explode animation names were not updated.

**Root Cause:** `alliance.py` uses old naming like `PeaNormalExplode` and `BulletMushRoomExplode`, but the actual graphics are named `ArcaneNormalExplode` and `MagicBoltMysteryExplode`.

## What Changes

1. **Fix explode animation names in MagicBolt.load_images()**
   - `PeaNormalExplode` → `ArcaneNormalExplode`
   - `BulletMushRoomExplode` → `MagicBoltMysteryExplode`

2. **Add error handling for missing GFX entries** to prevent crashes if naming issues remain

## Capabilities

### New Capabilities

None - bug fix only

### Modified Capabilities

None

## Impact

**Files Modified:**
- `source/component/alliance.py` - Fix explode animation names in MagicBolt class

**Affected Components:**
- Mage (ArcaneShooter)
- FireMage (ArcaneRepeater)
- ArcaneMage (ArcaneTriple)
- IceMage
- PuffMystery

**No Breaking Changes**
