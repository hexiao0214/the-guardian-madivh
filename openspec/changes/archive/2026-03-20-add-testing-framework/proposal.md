# Proposal: Add Complete Testing Framework

## Why

The game needs a robust testing framework to ensure code quality and prevent regressions. Currently, there's only a basic `TestHelper` class without proper test infrastructure. As the codebase grows (7+ changes archived), automated testing becomes critical for maintaining stability.

## What Changes

### 1. Testing Infrastructure
- **pytest** as the test runner
- **conftest.py** for shared fixtures (Level instance, screen mock)
- **tests/** directory structure with organized test modules

### 2. Test Categories

#### Unit Tests (`tests/unit/`)
- Component-level tests (Alliance, Horde, MagicBolt)
- State machine tests
- Utility function tests

#### Integration Tests (`tests/integration/`)
- Game state tests
- Level initialization tests
- Plant/Zombie interaction tests

#### Simulation Tests (`tests/simulation/`)
- Click simulation scenarios using TestHelper
- Game flow tests (start → play → end)
- Combat behavior tests

### 3. OpenCode Slash Commands

Add new slash commands to OpenCode:
- `/game-test` - Run all tests
- `/game-test unit` - Run unit tests only
- `/game-test simulation` - Run simulation tests only
- `/game-test --watch` - Watch mode for continuous testing

### 4. CI/CD Support
- `pytest.ini` configuration
- Test coverage report setup
- GitHub Actions workflow template

## Capabilities

### New Capabilities

- `pytest-infrastructure`: pytest configuration and fixtures
- `unit-tests`: Component-level unit tests
- `simulation-tests`: Click simulation tests using TestHelper
- `opencode-test-commands`: Slash commands for test execution

## Impact

### New Files Created
```
tests/
├── __init__.py
├── conftest.py              # Shared fixtures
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
pytest.ini
.github/workflows/test.yml (optional)
```

### Modified Files
- `.opencode/skills/` - Add test command skills

### Dependencies
- pytest (dev dependency)
- pytest-cov (optional, for coverage)
