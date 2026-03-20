# Proposal: Fix Mage Attack Range and Animation

## Why

The Mage (ArcaneShooter) unit stops attacking when zombies get too close, causing them to reach and attack plants unimpeded. The current attack range check uses zombie position incorrectly for ranged units, and attack animations may fail to load silently.

## What Changes

1. **Fix Mage Attack Range**: Update `canAttack()` in `Alliance` class to properly handle ranged units that should attack zombies at extended distances
2. **Add Attack Range Parameter**: Create a configurable attack range system for different plant types
3. **Add Attack Animation Validation**: Ensure Mage attack animations load properly and add fallback behavior
4. **Fix other ranged units**: Apply the same fix to FireMage, ArcaneMage, IceMage, ScaredyMystic

## Capabilities

### New Capabilities

- `ranged-attack-support`: Plants can have configurable attack ranges, enabling ranged plants to attack zombies beyond adjacent cells

### Modified Capabilities

- None (bug fixes, no requirement changes)

## Impact

- **Files Modified**:
  - `source/component/alliance.py` - Fix canAttack() range logic, add attack_range parameter
- **Affected Units**: Mage, FireMage, ArcaneMage, IceMage, ScaredyMystic
- **No Breaking Changes**: These are bug fixes that improve game balance
