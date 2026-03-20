"""
Unit tests for MagicBolt (projectile) component.

Tests MagicBolt creation, flight, and explosion behavior.
"""

import pytest
import pygame as pg


class TestMagicBoltCreation:
    """Tests for MagicBolt instantiation and initialization."""

    def test_magicbolt_has_name(self, alliance_module, pygame):
        """MagicBolt should have the correct name attribute."""
        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)

        assert bolt.name == "ArcaneNormal"

    def test_magicbolt_has_destination_y(self, alliance_module, pygame):
        """MagicBolt should store destination y coordinate."""
        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)

        assert bolt.dest_y == 300

    def test_magicbolt_has_damage(self, alliance_module, pygame):
        """MagicBolt should store damage value."""
        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 5, False)

        assert bolt.damage == 5

    def test_magicbolt_has_ice_flag(self, alliance_module, pygame):
        """MagicBolt should store ice flag."""
        bolt_normal = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)
        bolt_ice = alliance_module.MagicBolt(100, 200, 300, "ArcaneIce", 1, True)

        assert bolt_normal.ice is False
        assert bolt_ice.ice is True

    def test_magicbolt_starts_in_fly_state(self, alliance_module, pygame):
        """MagicBolt should start in FLY state."""
        from source import constants as c

        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)

        assert bolt.state == c.FLY

    def test_magicbolt_has_velocity(self, alliance_module, pygame):
        """MagicBolt should have velocity values."""
        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)

        assert hasattr(bolt, "x_vel")
        assert hasattr(bolt, "y_vel")
        assert bolt.x_vel == 4

    def test_magicbolt_y_velocity_positive_when_flying_down(
        self, alliance_module, pygame
    ):
        """MagicBolt should have positive y_vel when flying to lower destination."""
        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)

        assert bolt.y_vel == 4

    def test_magicbolt_y_velocity_negative_when_flying_up(
        self, alliance_module, pygame
    ):
        """MagicBolt should have negative y_vel when flying to higher destination."""
        bolt = alliance_module.MagicBolt(100, 300, 200, "ArcaneNormal", 1, False)

        assert bolt.y_vel == -4


class TestMagicBoltPosition:
    """Tests for MagicBolt position management."""

    def test_magicbolt_initial_x_position(self, alliance_module, pygame):
        """MagicBolt should start at specified x position."""
        bolt = alliance_module.MagicBolt(150, 200, 300, "ArcaneNormal", 1, False)

        assert bolt.rect.x == 150

    def test_magicbolt_initial_y_position(self, alliance_module, pygame):
        """MagicBolt should start at specified y position."""
        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)

        assert bolt.rect.y == 200


class TestMagicBoltExplosion:
    """Tests for MagicBolt explosion behavior."""

    def test_set_explode_changes_state(self, alliance_module, pygame):
        """setExplode() should change state to EXPLODE."""
        from source import constants as c

        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)
        bolt.current_time = 1000

        bolt.setExplode()

        assert bolt.state == c.EXPLODE

    def test_set_explode_sets_timer(self, alliance_module, pygame):
        """setExplode() should set explode_timer."""
        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)
        bolt.current_time = 500

        bolt.setExplode()

        assert bolt.explode_timer == 500

    def test_set_explode_switches_to_explode_frames(self, alliance_module, pygame):
        """setExplode() should switch to explode frames."""
        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)
        bolt.current_time = 1000

        original_frames = bolt.frames.copy() if bolt.frames else []
        bolt.setExplode()

        # After setExplode, frames should be explode_frames
        assert bolt.frames == bolt.explode_frames


class TestMagicBoltFlight:
    """Tests for MagicBolt flight movement."""

    def test_flying_increases_x_position(self, alliance_module, pygame):
        """Flying should increase x position."""
        from source import constants as c

        bolt = alliance_module.MagicBolt(100, 200, 250, "ArcaneNormal", 1, False)
        bolt.current_time = 0

        # Update to advance flight
        bolt.update({"current time": 100})

        # x_vel is 4, so position should increase
        assert bolt.rect.x > 100

    def test_flying_moves_toward_destination_y(self, alliance_module, pygame):
        """Flying should move y position toward destination."""
        bolt = alliance_module.MagicBolt(100, 200, 250, "ArcaneNormal", 1, False)
        initial_y = bolt.rect.y

        # Update flight
        bolt.update({"current time": 100})

        # Should be moving toward dest_y (250)
        if bolt.dest_y > initial_y:
            assert bolt.rect.y > initial_y
        else:
            assert bolt.rect.y < initial_y

    def test_flying_reaches_destination_and_continues_x(self, alliance_module, pygame):
        """When reaching destination y, should continue moving in x direction."""
        bolt = alliance_module.MagicBolt(100, 200, 200, "ArcaneNormal", 1, False)
        bolt.rect.y = 200  # Already at destination

        # Update
        bolt.update({"current time": 100})

        # x should still increase
        assert bolt.rect.x > 100


class TestMagicBoltCleanup:
    """Tests for MagicBolt cleanup/removal."""

    def test_exploding_kills_after_delay(self, alliance_module, pygame):
        """Exploding should kill MagicBolt after 500ms delay."""
        from source import constants as c

        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)
        bolt.current_time = 1000
        bolt.setExplode()

        # Should not be killed immediately
        assert bolt.state == c.EXPLODE

        # Update after delay
        bolt.current_time = 1501
        bolt.update({"current time": 1501})

        # Should be killed (removed from sprite group)
        assert not bolt.alive()

    def test_flying_off_screen_gets_killed(self, alliance_module, pygame):
        """Flying MagicBolt should be killed when x > SCREEN_WIDTH."""
        from source import constants as c

        bolt = alliance_module.MagicBolt(100, 200, 300, "ArcaneNormal", 1, False)
        bolt.rect.x = c.SCREEN_WIDTH - 5  # Near edge

        # Update to move off screen
        bolt.update({"current time": 100})

        # Should be killed
        assert not bolt.alive()
