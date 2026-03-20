"""
pytest configuration and shared fixtures for game tests.

This module provides fixtures for testing game components including:
- pygame initialization
- game info dictionary
- Alliance (plant) instances
- Horde (zombie) instances
- MagicBolt projectiles
"""

import sys
import pytest

# Add project root to path
sys.path.insert(0, ".")


@pytest.fixture(scope="session")
def pygame():
    """Initialize pygame for tests (session-scoped)."""
    import pygame

    pygame.init()
    pygame.display.set_mode((800, 600))
    yield pygame
    pygame.quit()


@pytest.fixture
def game_info():
    """Basic game info dictionary for update methods."""
    return {
        "current_time": 0,
        "game_time_elapsed": 0,
    }


@pytest.fixture
def screen(pygame):
    """Create a test screen surface."""
    return pygame.display.set_mode((800, 600))


@pytest.fixture
def constants():
    """Import constants module."""
    from source import constants as c

    return c


@pytest.fixture
def alliance_module():
    """Import alliance module."""
    from source.component import alliance

    return alliance


@pytest.fixture
def horde_module():
    """Import horde module."""
    from source.component import horde

    return horde


@pytest.fixture
def tool_module():
    """Import tool module."""
    from source import tool

    return tool


@pytest.fixture
def mock_zombie(alliance_module, pygame):
    """Create a mock zombie for testing Alliance.canAttack()."""

    class MockZombie:
        def __init__(self):
            self.rect = pygame.Rect(500, 100, 50, 100)
            self.state = "walk"

    return MockZombie()
