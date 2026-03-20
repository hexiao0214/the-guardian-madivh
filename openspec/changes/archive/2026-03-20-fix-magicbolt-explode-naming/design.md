## Context

The project underwent a naming change from Plants/Zombies to Alliance/Horde, and Bullet/Pea terminology to MagicBolt/Arcane terminology. However, the MagicBolt class's `load_images()` method still uses old explode animation names.

**Current Broken Code:**
```python
def load_images(self):
    if self.name == c.MAGICBOLT_MYSTERY:
        explode_name = "BulletMushRoomExplode"  # Wrong name
    else:
        explode_name = "PeaNormalExplode"  # Wrong name
```

**Actual Graphics Available:**
- `resources/graphics/MagicBolts/ArcaneNormalExplode/`
- `resources/graphics/MagicBolts/MagicBoltMysteryExplode/`

## Goals / Non-Goals

**Goals:**
- Fix explode animation names to match actual graphics
- Add defensive error handling for missing GFX

**Non-Goals:**
- Not renaming graphics folders (they're correct)
- Not changing game mechanics

## Decisions

### Decision 1: Fix Names Directly

**Chosen:** Update explode_name strings to match actual graphics folders

```python
if self.name == c.MAGICBOLT_MYSTERY:
    explode_name = "MagicBoltMysteryExplode"  # Correct
else:
    explode_name = "ArcaneNormalExplode"  # Correct
```

### Decision 2: Add GFX Existence Check

**Chosen:** Add check before loading frames, log warning if missing

```python
if explode_name not in tool.GFX:
    logger.warning(f"Missing explode animation: {explode_name}")
```

## Risks / Trade-offs

| Risk | Mitigation |
|------|------------|
| Other naming issues exist | Search for similar patterns |
| Graphics still missing | Add error handling |

## Open Questions

None - this is a straightforward naming fix.
