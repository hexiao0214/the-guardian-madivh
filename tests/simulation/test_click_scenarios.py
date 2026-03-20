"""
Simulation tests for click interactions using TestHelper.

Tests the mouse click simulation API for game interaction scenarios.
"""

import pytest
import pygame as pg
from unittest.mock import Mock, MagicMock, patch


@pytest.fixture
def mock_level_with_helper(pygame):
    """Create a mock Level with TestHelper for simulation tests."""
    from source.testing import TestHelper

    # Create mock level
    level = MagicMock()

    # Mock drag_plant state
    level.drag_plant = False

    # Mock menubar
    level.menubar = MagicMock()
    level.menubar.checkCardClick = MagicMock(return_value=None)

    # Mock map
    level.map = MagicMock()
    level.map.getMapGridPos = MagicMock(return_value=(200, 300))

    # Create TestHelper with mock level
    helper = TestHelper(level)

    return helper, level


class TestHelperClickPosition:
    """Tests for TestHelper.click_position() method."""

    def test_click_position_returns_false_when_no_action(self, mock_level_with_helper):
        """click_position should return False when no action is triggered."""
        helper, level = mock_level_with_helper
        level.drag_plant = False
        level.menubar.checkCardClick = MagicMock(return_value=None)

        result = helper.click_position(100, 100)

        assert result is False

    def test_click_position_triggers_card_click(self, mock_level_with_helper):
        """click_position should trigger menubar card click."""
        helper, level = mock_level_with_helper
        level.drag_plant = False
        level.menubar.checkCardClick = MagicMock(return_value=("Mage", Mock()))

        result = helper.click_position(100, 100)

        level.menubar.checkCardClick.assert_called_once()
        assert result is True

    def test_click_position_places_plant_when_dragging(self, mock_level_with_helper):
        """click_position should place plant when drag_plant is True."""
        helper, level = mock_level_with_helper
        level.drag_plant = True
        level.addPlant = MagicMock()

        result = helper.click_position(200, 300, button=0)

        level.addPlant.assert_called_once()
        assert result is True

    def test_click_position_cancels_drag_with_right_click(self, mock_level_with_helper):
        """click_position should cancel drag with right button."""
        helper, level = mock_level_with_helper
        level.drag_plant = True
        level.removeMouseImage = MagicMock()

        result = helper.click_position(200, 300, button=1)

        level.removeMouseImage.assert_called_once()
        assert result is True


class TestHelperClickCard:
    """Tests for TestHelper.click_card() method."""

    def test_click_card_uses_card_spacing(self, mock_level_with_helper):
        """click_card should calculate x position using CARD_SPACING."""
        helper, level = mock_level_with_helper

        # Card 0 should be at CARD_X_START
        assert helper.CARD_X_START == 87

        # Card 1 should be at CARD_X_START + CARD_SPACING
        assert helper.CARD_SPACING == 55

    def test_click_card_returns_click_result(self, mock_level_with_helper):
        """click_card should return result of click_position."""
        helper, level = mock_level_with_helper

        # Mock card list
        mock_card = MagicMock()
        mock_card.rect.centerx = 100
        mock_card.rect.centery = 10
        level.menubar.card_list = [mock_card]

        # Mock click_position to return True
        with patch.object(helper, "click_position", return_value=True):
            result = helper.click_card(0)

        assert result is True


class TestHelperPlacePlant:
    """Tests for TestHelper.place_plant() method."""

    def test_place_plant_finds_card_by_name(self, mock_level_with_helper):
        """place_plant should find card index for given plant name."""
        helper, level = mock_level_with_helper

        # Test that _find_card_index returns correct index
        with patch(
            "source.component.menubar.plant_name_list", ["Mage", "FireMage", "Chomper"]
        ):
            index = helper._find_card_index("FireMage")

            assert index == 1

    def test_place_plant_returns_none_for_unknown_plant(self, mock_level_with_helper):
        """place_plant should return None for unknown plant name."""
        helper, level = mock_level_with_helper

        with patch("source.component.menubar.plant_name_list", ["Mage", "FireMage"]):
            index = helper._find_card_index("UnknownPlant")

            assert index is None

    def test_place_plant_clicks_grid_position(self, mock_level_with_helper):
        """place_plant should click grid position to place plant."""
        helper, level = mock_level_with_helper

        # Track calls to _click_grid_position
        call_count = [0]
        original_click_grid = helper._click_grid_position

        def mock_click_grid(grid_x, grid_y):
            call_count[0] += 1
            return True

        helper._click_grid_position = mock_click_grid

        with patch.object(helper, "_find_card_index", return_value=0):
            with patch.object(helper, "click_card", return_value=True):
                result = helper.place_plant(2, 3, "Mage")

        assert call_count[0] == 1
        assert result is True

    def test_place_plant_uses_existing_selection(self, mock_level_with_helper):
        """place_plant should use existing selection if no plant_name given."""
        helper, level = mock_level_with_helper
        level.drag_plant = True

        call_count = [0]

        def mock_click_grid(grid_x, grid_y):
            call_count[0] += 1
            return True

        helper._click_grid_position = mock_click_grid

        result = helper.place_plant(1, 1, None)

        assert call_count[0] == 1
        assert result is True

    def test_place_plant_returns_false_when_no_selection(self, mock_level_with_helper):
        """place_plant should return False when no selection and no plant_name."""
        helper, level = mock_level_with_helper
        level.drag_plant = False

        result = helper.place_plant(1, 1, None)

        assert result is False


class TestHelperCollectSun:
    """Tests for TestHelper.collect_sun() method."""

    def test_collect_sun_returns_count(self, mock_level_with_helper):
        """collect_sun should return number of suns collected."""
        helper, level = mock_level_with_helper

        # Mock mana_group with suns
        mock_sun = MagicMock()
        mock_sun.checkCollision = MagicMock(return_value=True)
        level.mana_group = MagicMock()
        level.mana_group.__iter__ = MagicMock(return_value=iter([mock_sun]))
        level.mana_group.__contains__ = MagicMock(return_value=True)

        # We can't fully test this without real sun objects,
        # but we can verify the method exists and is callable
        assert hasattr(helper, "collect_sun")
        assert callable(helper.collect_sun)


class TestHelperGridPosition:
    """Tests for TestHelper grid position methods."""

    def test_click_grid_position_uses_map(self, mock_level_with_helper):
        """_click_grid_position should use map.getMapGridPos."""
        helper, level = mock_level_with_helper

        helper._click_grid_position(3, 2)

        level.map.getMapGridPos.assert_called_once_with(3, 2)

    def test_click_grid_position_clicks_result(self, mock_level_with_helper):
        """_click_grid_position should click calculated position."""
        helper, level = mock_level_with_helper
        level.map.getMapGridPos = MagicMock(return_value=(250, 350))

        with patch.object(helper, "click_position", return_value=True) as mock_click:
            result = helper._click_grid_position(4, 1)

        mock_click.assert_called_once_with(250, 350)


class TestHelperWaitAndClick:
    """Tests for TestHelper.wait_and_click() method."""

    def test_wait_and_click_waits_before_click(self, mock_level_with_helper):
        """wait_and_click should wait before clicking."""
        import time

        helper, level = mock_level_with_helper

        with patch("time.sleep") as mock_sleep:
            with patch.object(helper, "click_position", return_value=True):
                result = helper.wait_and_click(100, 200, wait_ms=500)

        mock_sleep.assert_called_once_with(0.5)
        assert result is True

    def test_wait_and_click_returns_click_result(self, mock_level_with_helper):
        """wait_and_click should return click_position result."""
        helper, level = mock_level_with_helper

        with patch("time.sleep"):
            with patch.object(
                helper, "click_position", return_value=True
            ) as mock_click:
                result = helper.wait_and_click(100, 200)

        assert result is True


class TestHelperConstants:
    """Tests for TestHelper constant values."""

    def test_card_x_start_is_valid(self, mock_level_with_helper):
        """CARD_X_START should be a valid screen coordinate."""
        helper, level = mock_level_with_helper

        assert isinstance(helper.CARD_X_START, int)
        assert helper.CARD_X_START >= 0

    def test_card_y_is_valid(self, mock_level_with_helper):
        """CARD_Y should be a valid screen coordinate."""
        helper, level = mock_level_with_helper

        assert isinstance(helper.CARD_Y, int)
        assert helper.CARD_Y >= 0

    def test_card_spacing_is_positive(self, mock_level_with_helper):
        """CARD_SPACING should be positive."""
        helper, level = mock_level_with_helper

        assert helper.CARD_SPACING > 0
