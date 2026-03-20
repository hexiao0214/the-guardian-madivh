"""
Integration tests for Level game state.

Tests Level state transitions, plant placement, and zombie management.
Note: These tests use mocking to avoid requiring full game assets.
"""

import pytest
import pygame as pg
from unittest.mock import Mock, patch, MagicMock
import json
import os


@pytest.fixture
def mock_level(pygame):
    """Create a Level instance with mocked dependencies."""
    from source.state import level

    # Mock the map data before importing level
    mock_map_data = {"background_type": 0, "init_mana_value": 150, "horde_list": []}

    with patch("source.state.level.tool") as mock_tool:
        # Mock GFX and other tool attributes
        mock_tool.GFX = {}
        mock_tool.SCREEN = pg.display.set_mode((800, 600))

        with patch("builtins.open", create=True) as mock_open:
            mock_open.return_value.__enter__ = lambda s: s
            mock_open.return_value.__exit__ = Mock(return_value=False)
            mock_open.return_value.read = lambda: json.dumps(mock_map_data)

            lvl = level.Level()
            lvl.startup(0, {"level num": 1, "current time": 0})

    return lvl


class TestLevelInitialization:
    """Tests for Level initialization and startup."""

    def test_level_has_map(self, mock_level):
        """Level should have a map object."""
        assert mock_level.map is not None

    def test_level_has_background(self, mock_level):
        """Level should have a background surface."""
        assert hasattr(mock_level, "background")
        assert isinstance(mock_level.background, pg.Surface)

    def test_level_initial_state(self, mock_level):
        """Level should start in CHOOSE state for static bar type."""
        from source import constants as c

        assert mock_level.state == c.CHOOSE


class TestLevelStateTransitions:
    """Tests for Level state transitions."""

    def test_init_play_changes_state_to_play(self, mock_level):
        """initPlay() should change state to PLAY."""
        from source import constants as c

        mock_level.initPlay([])

        assert mock_level.state == c.PLAY

    def test_init_play_creates_menubar(self, mock_level):
        """initPlay() should create a menubar."""
        mock_level.initPlay([])

        assert hasattr(mock_level, "menubar")

    def test_init_play_creates_sprite_groups(self, mock_level):
        """initPlay() should create all sprite groups."""
        mock_level.initPlay([])

        assert hasattr(mock_level, "plant_groups")
        assert hasattr(mock_level, "zombie_groups")
        assert hasattr(mock_level, "bullet_groups")
        assert hasattr(mock_level, "mana_group")

    def test_init_play_sets_drag_plant_false(self, mock_level):
        """initPlay() should set drag_plant to False."""
        mock_level.initPlay([])

        assert mock_level.drag_plant is False


class TestLevelPlantGroups:
    """Tests for Level plant group management."""

    def test_plant_groups_has_correct_row_count(self, mock_level):
        """Plant groups should have map_y_len rows."""
        mock_level.initPlay([])

        assert len(mock_level.plant_groups) == mock_level.map_y_len

    def test_zombie_groups_has_correct_row_count(self, mock_level):
        """Zombie groups should have map_y_len rows."""
        mock_level.initPlay([])

        assert len(mock_level.zombie_groups) == mock_level.map_y_len

    def test_bullet_groups_has_correct_row_count(self, mock_level):
        """Bullet groups should have map_y_len rows."""
        mock_level.initPlay([])

        assert len(mock_level.bullet_groups) == mock_level.map_y_len


class TestLevelZombieManagement:
    """Tests for Level zombie spawning and management."""

    def test_zombie_list_is_loaded(self, mock_level):
        """Zombie list should be loaded from map data."""
        assert hasattr(mock_level, "zombie_list")

    def test_zombie_start_time_initialized(self, mock_level):
        """Zombie start time should be initialized to 0."""
        mock_level.initPlay([])

        assert mock_level.zombie_start_time == 0


class TestLevelCars:
    """Tests for Level car (lawn mower) management."""

    def test_cars_are_created(self, mock_level):
        """Cars should be created for each row."""
        mock_level.initPlay([])

        assert hasattr(mock_level, "cars")
        assert len(mock_level.cars) == mock_level.map_y_len


class TestLevelManaProduction:
    """Tests for Level mana (sun) production."""

    def test_mana_production_flag_for_day_background(self, mock_level):
        """produce_mana should be True for day background."""
        mock_level.initPlay([])

        # Default background_type is 0 (day)
        if mock_level.background_type == 0:
            assert mock_level.produce_mana is True

    def test_mana_timer_initialized(self, mock_level):
        """Mana timer should be initialized on play start."""
        mock_level.initPlay([])

        assert hasattr(mock_level, "mana_timer")


class TestLevelGameInfo:
    """Tests for Level game_info management."""

    def test_game_info_has_current_time(self, mock_level):
        """game_info should track current_time."""
        assert c.CURRENT_TIME in mock_level.game_info

    def test_game_info_has_level_num(self, mock_level):
        """game_info should track level_num."""
        assert c.LEVEL_NUM in mock_level.game_info

    def test_current_time_updated_on_update(self, mock_level):
        """current_time should be updated when level updates."""
        mock_level.initPlay([])

        mock_level.update(pg.Surface((800, 600)), 5000, None, (False, False, False))

        assert mock_level.current_time == 5000


class TestLevelMapIntegration:
    """Tests for Level-Map integration."""

    def test_level_uses_map_for_grid_positions(self, mock_level):
        """Level should use map for grid position calculations."""
        grid_x, grid_y = 3, 2

        x, y = mock_level.map.getMapGridPos(grid_x, grid_y)

        assert isinstance(x, int)
        assert isinstance(y, int)
        assert x >= 0
        assert y >= 0
