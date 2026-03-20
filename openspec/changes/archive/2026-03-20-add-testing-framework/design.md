## Context

The game currently lacks proper testing infrastructure. We need to create a complete testing framework that:
1. Uses pytest (standard Python testing)
2. Provides fixtures for game state
3. Enables click simulation testing
4. Integrates with OpenCode slash commands

## Goals / Non-Goals

**Goals:**
- pytest-based testing framework
- Fixtures for Level, Alliance, Horde instances
- Simulation tests using existing TestHelper
- OpenCode slash commands for test execution

**Non-Goals:**
- Not replacing existing game logic
- Not adding GUI testing (headless tests only)
- Not CI/CD setup (just the OpenCode commands)

## Decisions

### Decision 1: pytest as Test Runner

**Chosen**: pytest
- Standard, widely used
- Good fixtures support
- Easy integration with OpenCode

### Decision 2: Fixture Strategy

```python
# conftest.py
import pytest
import sys
sys.path.insert(0, '.')

@pytest.fixture
def game_info():
    """Basic game info dict"""
    return {c.CURRENT_TIME: 0, c.GAME_TIME_ELAPSED: 0}

@pytest.fixture  
def level(pygame, game_info):
    """Level instance for integration tests"""
    from source.state.level import Level
    level = Level()
    level.initLevel()
    yield level
    # cleanup if needed
```

### Decision 3: OpenCode Command Design

```python
# Slash command: /game-test
# Options:
#   - (no args): Run all tests
#   - unit: Run unit tests only
#   - integration: Run integration tests only  
#   - simulation: Run simulation tests only
#   - <pattern>: Run tests matching pattern

# Implementation: Shell out to pytest
```

## Implementation Structure

```
tests/
├── __init__.py
├── conftest.py           # Shared fixtures
├── unit/
│   ├── __init__.py
│   ├── test_alliance.py
│   ├── test_horde.py
│   └── test_magicbolt.py
├── integration/
│   ├── __init__.py
│   └── test_level.py
└── simulation/
    ├── __init__.py
    └── test_click_scenarios.py
```

## OpenCode Skill Structure

```
.opencode/skills/
├── ...existing skills...
└── game-test/
    └── SKILL.md          # Command implementation
```

## OpenCode Command Implementation

The skill will:
1. Parse arguments (unit/integration/simulation/all)
2. Execute pytest with appropriate paths
3. Capture and format output
4. Return results to user

Example SKILL.md:
```markdown
# /game-test

Run game tests using pytest.

## Usage
/game-test [unit|integration|simulation|all]

## Examples
/game-test           # Run all tests
/game-test unit      # Run unit tests only
/game-test simulation # Run simulation tests only
```
