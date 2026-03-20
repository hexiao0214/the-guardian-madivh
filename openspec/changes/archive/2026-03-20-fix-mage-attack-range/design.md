## Context

The game uses a Plants vs Zombies-style architecture with ranged plants (Mage, FireMage, etc.) that should shoot projectiles at zombies. The current `canAttack()` implementation incorrectly uses `zombie.rect.right` as the attack boundary, which causes ranged plants to stop attacking when zombies get too close.

**Current Behavior:**
```python
def canAttack(self, zombie):
    if (
        self.state != c.SLEEP
        and zombie.state != c.DIE
        and self.rect.x <= zombie.rect.right  # Problem: stops when zombie is close
    ):
        return True
```

**Issue:** Zombies move LEFT (decreasing x). When `zombie.rect.right` becomes < `self.rect.x`, attack stops.

## Goals / Non-Goals

**Goals:**
- Fix ranged plants to continue attacking as zombies approach
- Add configurable attack range for different plant types
- Ensure attack animations load properly with fallback behavior

**Non-Goals:**
- Not changing melee plant behavior (Chomper, ThornBush, etc.)
- Not adding new plant types
- Not modifying zombie behavior

## Decisions

### Decision 1: Add attack_range attribute to Alliance class

**Chosen:** Add a configurable `attack_range` attribute defaulting to 0 (melee)

**Implementation:**
```python
class Alliance:
    def __init__(self, ...):
        self.attack_range = 0  # Default: melee range
```

**Rationale:** Clean separation between ranged and melee plants. Melee plants (attack_range=0) use the current check. Ranged plants override this value.

**Alternative Considered:** Check plant name/type dynamically
- Rejected: More complex, harder to extend

### Decision 2: Attack range check logic

**Chosen:** For ranged plants, check if zombie is within `attack_range` pixels of the plant

```python
def canAttack(self, zombie):
    if self.state != c.SLEEP and zombie.state != c.DIE:
        if self.attack_range == 0:
            # Melee: must be within reach
            return self.rect.x <= zombie.rect.right
        else:
            # Ranged: zombie must be within range
            return zombie.rect.x < self.rect.x + self.attack_range
```

**Rationale:** Ranged plants should attack ANY zombie to their right that's within range, regardless of how close the zombie gets.

### Decision 3: Mage and similar plants get attack_range

**Plants to modify:**
- Mage (ArcaneShooter): attack_range = c.SCREEN_WIDTH (attack any zombie)
- FireMage: attack_range = c.SCREEN_WIDTH
- ArcaneMage: attack_range = c.SCREEN_WIDTH
- IceMage: attack_range = c.SCREEN_WIDTH
- ScaredyMystic: attack_range = c.GRID_X_SIZE * 2 (shorter range)

**Rationale:** These plants shoot projectiles that can hit any zombie. The current behavior of stopping when zombies are close defeats their ranged purpose.

### Decision 4: Attack animation fallback

**Implementation:**
```python
def loadAttackAnimation(self):
    attack_name = self.name + "Attack"
    if attack_name in tool.GFX:
        self.attack_frames = []
        self.loadFrames(self.attack_frames, attack_name, 1)
    else:
        logger.warning(f"Missing attack animation for: {self.name}")
        # Use idle frames as fallback, attack still works
```

**Rationale:** Attack logic should work even without attack animation frames.

## Risks / Trade-offs

| Risk | Mitigation |
|------|------------|
| Ranged plants attack zombies too close | Ranged plants still need zombies to be at/beyond the plant position to trigger attack |
| Attack animation missing | Fallback to idle frames, attack still fires projectiles |

## Open Questions

1. Should we limit attack range to screen width or allow unlimited?
2. Do we need to show visual indicator of attack range in-game?
