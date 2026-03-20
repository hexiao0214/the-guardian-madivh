## Context

The project has undergone a naming change from "Plants vs Zombies" style to "Alliance vs Horde" style. However, the legacy `plant.py` and `zombie.py` files were kept for reference but are no longer actively used.

**Current State:**
- `alliance.py` - contains all alliance (plant) classes
- `horde.py` - contains all horde (zombie) classes
- `plant.py` - legacy, duplicate of alliance.py concepts
- `zombie.py` - legacy, duplicate of horde.py concepts

**level.py uses:**
```python
from source.component import map, alliance, horde, menubar
plant = alliance  # Alias for code readability
zombie = horde    # Alias for code readability
```

## Goals / Non-Goals

**Goals:**
- Remove confusing duplicate module files
- Keep the `plant` and `zombie` aliases in level.py for readability
- Clean up outdated comments in `__init__.py`

**Non-Goals:**
- Not changing any class names inside alliance.py or horde.py
- Not modifying game logic
- Not adding new features

## Decisions

### Decision 1: Keep Aliases in level.py

**Chosen**: Keep `plant = alliance` and `zombie = horde` aliases

**Rationale**: The aliases improve code readability. `plant.MysticFlower()` is clearer than `alliance.MysticFlower()`.

### Decision 2: Clean Up __init__.py

**Chosen**: Remove outdated comments about legacy modules

**Current:**
```python
# 保留旧的plant和zombie模块作为向后兼容别名
# 例如: from component import plant
```

**After:**
```python
# Alliance vs Horde game components
from . import alliance
from . import horde
```

## Risks / Trade-offs

| Risk | Mitigation |
|------|------------|
| Someone imported plant/zombie directly | No such imports found in codebase |
| Need old code for reference | Keep files in git history |

## Open Questions

None - this is a straightforward cleanup.
