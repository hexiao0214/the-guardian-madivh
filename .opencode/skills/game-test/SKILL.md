# /game-test

Run game tests using pytest.

## Description

Executes the game's test suite using pytest. Supports running all tests, or filtering by category (unit, integration, simulation).

## Usage

```
/game-test [options]
```

## Options

| Option | Description |
|--------|-------------|
| (none) | Run all tests |
| `unit` | Run unit tests only (tests/unit/) |
| `integration` | Run integration tests only (tests/integration/) |
| `simulation` | Run simulation tests only (tests/simulation/) |
| `-k <pattern>` | Run tests matching pattern |
| `-v` | Verbose output |
| `--cov` | Run with coverage report |

## Examples

```
/game-test
/game-test unit
/game-test simulation
/game-test -k mage
/game-test -v --cov
```

## Test Categories

### Unit Tests (tests/unit/)
- Component-level tests
- Alliance, Horde, MagicBolt classes
- Fast, isolated tests

### Integration Tests (tests/integration/)
- Level state tests
- Game flow tests
- Component interaction tests

### Simulation Tests (tests/simulation/)
- Click simulation using TestHelper
- Game scenarios
- User interaction tests

## Technical Details

- Uses pytest as the test runner
- PYTHONPATH automatically set to project root
- Results formatted for readability
