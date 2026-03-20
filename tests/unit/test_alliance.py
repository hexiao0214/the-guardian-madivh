"""
Unit tests for Alliance (plant) components.

Tests the canAttack() method and other core Alliance functionality.
"""

import pytest
import pygame as pg


class TestAllianceCanAttack:
    """Tests for Alliance.canAttack() method."""

    def _create_mock_zombie(self):
        """Helper to create a mock zombie for testing."""

        class MockZombie:
            def __init__(self):
                self.rect = pg.Rect(500, 100, 50, 100)
                self.state = "walk"

        return MockZombie()

    def test_cannot_attack_when_sleeping(self, alliance_module, pygame):
        """Plant should not attack when in SLEEP state."""
        from source import constants as c

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(100, 200, "Mage", 5, pg.sprite.Group())
        plant.state = c.SLEEP
        zombie = self._create_mock_zombie()

        assert plant.canAttack(zombie) is False

    def test_cannot_attack_dead_zombie(self, alliance_module, pygame):
        """Plant should not attack zombie in DIE state."""
        from source import constants as c

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(100, 200, "Mage", 5, pg.sprite.Group())
        zombie = self._create_mock_zombie()
        zombie.state = c.DIE

        assert plant.canAttack(zombie) is False

    def test_melee_plant_logic_for_attack_range(self, alliance_module, pygame):
        """Melee plants have attack_range=0."""
        from source import constants as c

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(100, 200, "Chomper", 5, pg.sprite.Group())

        # Melee plants should have attack_range = 0
        assert plant.attack_range == 0

    def test_ranged_plant_logic_for_attack_range(self, alliance_module, pygame):
        """Ranged plants can set custom attack_range."""
        from source import constants as c

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(100, 200, "Mage", 5, pg.sprite.Group())
        plant.attack_range = 300

        # Ranged plants should have custom attack_range
        assert plant.attack_range == 300


class TestAllianceState:
    """Tests for Alliance state management."""

    def test_set_attack_changes_state(self, alliance_module, pygame):
        """setAttack() should change state to ATTACK."""
        from source import constants as c

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(100, 200, "Mage", 5, pg.sprite.Group())
        assert plant.state == c.IDLE

        plant.setAttack()
        assert plant.state == c.ATTACK

    def test_set_idle_changes_state(self, alliance_module, pygame):
        """setIdle() should change state to IDLE."""
        from source import constants as c

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(100, 200, "Mage", 5, pg.sprite.Group())
        plant.state = c.ATTACK

        plant.setIdle()
        assert plant.state == c.IDLE


class TestAllianceDamage:
    """Tests for Alliance damage handling."""

    def test_take_damage_reduces_health(self, alliance_module, pygame):
        """setDamage() should reduce health."""

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(100, 200, "Mage", 5, pg.sprite.Group())
        plant.current_time = 1000
        initial_health = plant.health

        plant.setDamage(2, None)

        assert plant.health == initial_health - 2

    def test_take_damage_sets_hit_timer(self, alliance_module, pygame):
        """setDamage() should set hit_timer."""

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(100, 200, "Mage", 5, pg.sprite.Group())
        plant.current_time = 1000

        plant.setDamage(1, None)

        assert plant.hit_timer == 1000

    def test_zero_health_kills_zombie_reference(self, alliance_module, pygame):
        """setDamage() to 0 should set kill_zombie reference."""

        class MockZombie:
            pass

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(100, 200, "Mage", 2, pg.sprite.Group())
        plant.current_time = 1000
        zombie = MockZombie()

        plant.setDamage(2, zombie)

        assert plant.kill_zombie == zombie


class TestAlliancePosition:
    """Tests for Alliance position methods."""

    def test_get_position_returns_tuple(self, alliance_module, pygame):
        """getPosition() should return (x, y) tuple."""

        class TestAlliance(alliance_module.Alliance):
            pass

        plant = TestAlliance(150, 250, "Mage", 5, pg.sprite.Group())

        pos = plant.getPosition()

        assert isinstance(pos, tuple)
        assert len(pos) == 2
        assert pos[0] == 150
        assert pos[1] == 250
