"""
Unit tests for Horde (zombie) components.

Tests the walking, attacking, and state management functionality.
"""

import pytest
import pygame as pg


class TestHordeMovement:
    """Tests for Horde walking/movement functionality."""

    def test_walking_decreases_x_position(self, horde_module, pygame):
        """Zombie should move left (decrease x) when walking normally."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        zombie.state = c.WALK
        zombie.walk_timer = 0
        zombie.current_time = 0

        initial_x = zombie.rect.x

        # Advance time past the walk interval
        zombie.current_time = c.ZOMBIE_WALK_INTERVAL + 1
        zombie.walking()

        assert zombie.rect.x < initial_x

    def test_hypno_walking_increases_x_position(self, horde_module, pygame):
        """Hypnotized zombie should move right (increase x) when walking."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        zombie.state = c.WALK
        zombie.walk_timer = 0
        zombie.current_time = 0
        zombie.is_hypno = True

        initial_x = zombie.rect.x

        zombie.current_time = c.ZOMBIE_WALK_INTERVAL + 1
        zombie.walking()

        assert zombie.rect.x > initial_x

    def test_walking_sets_walk_timer(self, horde_module, pygame):
        """Walking should set walk_timer when moving."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        zombie.state = c.WALK
        zombie.walk_timer = 0
        zombie.current_time = 100

        zombie.current_time = c.ZOMBIE_WALK_INTERVAL + 101
        zombie.walking()

        assert zombie.walk_timer > 0


class TestHordeState:
    """Tests for Horde state management."""

    def test_set_walk_changes_state(self, horde_module, pygame):
        """setWalk() should change state to WALK."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        zombie.state = c.ATTACK

        zombie.setWalk()

        assert zombie.state == c.WALK

    def test_set_attack_changes_state(self, horde_module, pygame):
        """setAttack() should change state to ATTACK."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        zombie.current_time = 1000

        class MockPrey:
            health = 5

            def setDamage(self, damage, is_plant=True):
                pass

        zombie.setAttack(MockPrey())

        assert zombie.state == "attack"

    def test_set_die_changes_state(self, horde_module, pygame):
        """setDie() should change state to DIE."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        zombie.state = c.WALK

        zombie.setDie()

        assert zombie.state == c.DIE


class TestHordeDamage:
    """Tests for Horde damage handling."""

    def test_take_damage_reduces_health(self, horde_module, pygame):
        """setDamage() should reduce health."""
        zombie = horde_module.Grunt(600, 200, None)
        zombie.current_time = 1000
        initial_health = zombie.health

        zombie.setDamage(2)

        assert zombie.health == initial_health - 2

    def test_take_damage_sets_hit_timer(self, horde_module, pygame):
        """setDamage() should set hit_timer."""
        zombie = horde_module.Grunt(600, 200, None)
        zombie.current_time = 1000

        zombie.setDamage(1)

        assert zombie.hit_timer == 1000

    def test_ice_damage_sets_ice_slow(self, horde_module, pygame):
        """setDamage() with ice=True should set ice_slow."""
        zombie = horde_module.Grunt(600, 200, None)
        zombie.current_time = 1000
        zombie.ice_slow_ratio = 1

        zombie.setDamage(1, ice=True)

        assert zombie.ice_slow_ratio == 2

    def test_zero_health_triggers_die(self, horde_module, pygame):
        """Health reaching 0 should trigger setDie() during walking."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        zombie.health = 1
        zombie.state = c.WALK
        zombie.current_time = 1000

        zombie.setDamage(1)
        zombie.walking()

        assert zombie.state == c.DIE


class TestHordeLostHead:
    """Tests for Horde lost head functionality."""

    def test_lost_head_sets_flag(self, horde_module, pygame):
        """setLostHead() should set losHead flag."""
        zombie = horde_module.Grunt(600, 200, None)
        zombie.current_time = 1000
        zombie.losHead = False

        zombie.setLostHead()

        assert zombie.losHead is True

    def test_lost_head_starts_timer(self, horde_module, pygame):
        """setLostHead() should start losthead_timer."""
        zombie = horde_module.Grunt(600, 200, None)
        zombie.current_time = 5000
        zombie.losthead_timer = 0

        zombie.setLostHead()

        assert zombie.losthead_timer == 5000

    def test_health_drop_to_losthead_triggers_change(self, horde_module, pygame):
        """Health dropping to LOSTHEAD_HEALTH should trigger lost head change."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        # Set health so after damage it drops to LOSTHEAD_HEALTH or below
        zombie.health = c.LOSTHEAD_HEALTH + 2  # 7 if LOSTHEAD=5
        zombie.losHead = False
        zombie.state = c.WALK
        zombie.current_time = 1000

        zombie.setDamage(2)  # Reduce to LOSTHEAD_HEALTH (5)
        zombie.walking()

        # Should have lost head (losHead_walk_frames loaded)
        assert zombie.losHead is True


class TestHordeIceSlow:
    """Tests for Horde ice slow effect."""

    def test_set_ice_slow_changes_ratio(self, horde_module, pygame):
        """setIceSlow() should set ice_slow_ratio to 2."""
        zombie = horde_module.Grunt(600, 200, None)
        zombie.current_time = 1000
        zombie.ice_slow_ratio = 1

        zombie.setIceSlow()

        assert zombie.ice_slow_ratio == 2

    def test_ice_slow_timer_starts(self, horde_module, pygame):
        """setIceSlow() should set ice_slow_timer."""
        zombie = horde_module.Grunt(600, 200, None)
        zombie.current_time = 3000

        zombie.setIceSlow()

        assert zombie.ice_slow_timer == 3000

    def test_ice_slow_reverts_after_time(self, horde_module, pygame):
        """Ice slow should revert to 1 after ICE_SLOW_TIME."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        zombie.ice_slow_ratio = 2
        zombie.ice_slow_timer = 1000
        zombie.current_time = 1000 + c.ICE_SLOW_TIME + 1

        zombie.updateIceSlow()

        assert zombie.ice_slow_ratio == 1


class TestHordeHypno:
    """Tests for Horde hypnosis functionality."""

    def test_set_hypno_sets_flag_and_changes_direction(self, horde_module, pygame):
        """setHypno() should set is_hypno flag and change state."""
        from source import constants as c

        zombie = horde_module.Grunt(600, 200, None)
        zombie.is_hypno = False
        zombie.state = c.WALK
        zombie.current_time = 1000

        zombie.setHypno()

        assert zombie.is_hypno is True
        assert zombie.state == c.WALK  # Should call setWalk()
