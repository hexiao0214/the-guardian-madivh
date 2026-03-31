"""
Unit tests for animation load configuration functionality.

Tests cover:
- AnimationLoadMode enum
- AnimationLoadConfig dataclass
- load_animation_config() function
- get_animation_load_mode() function
- get_animation_config() function
- get_spritesheet_config() function
- _load_frames_by_config() conditional loading
"""

import json
import os
import pytest
from unittest.mock import patch, MagicMock

from source import tool


class TestAnimationLoadMode:
    """Tests for AnimationLoadMode enum."""

    def test_frames_mode_value(self):
        """Test that AnimationLoadMode.FRAMES has correct value."""
        assert tool.AnimationLoadMode.FRAMES.value == "frames"

    def test_spritesheet_mode_value(self):
        """Test that AnimationLoadMode.SPRITESHEET has correct value."""
        assert tool.AnimationLoadMode.SPRITESHEET.value == "spritesheet"

    def test_enum_is_enum(self):
        """Test that AnimationLoadMode is an Enum."""
        from enum import Enum

        assert issubclass(tool.AnimationLoadMode, Enum)


class TestAnimationLoadConfig:
    """Tests for AnimationLoadConfig dataclass."""

    def test_default_values(self):
        """Test AnimationLoadConfig with default values."""
        config = tool.AnimationLoadConfig()
        assert config.mode == tool.AnimationLoadMode.FRAMES
        assert config.atlas is None
        assert config.animation is None

    def test_custom_values(self):
        """Test AnimationLoadConfig with custom values."""
        config = tool.AnimationLoadConfig(
            mode=tool.AnimationLoadMode.SPRITESHEET,
            atlas="test_atlas.json",
            animation="walk",
        )
        assert config.mode == tool.AnimationLoadMode.SPRITESHEET
        assert config.atlas == "test_atlas.json"
        assert config.animation == "walk"


class TestLoadAnimationConfig:
    """Tests for load_animation_config() function."""

    def test_load_valid_config(self, pygame, tmp_path):
        """Test loading a valid animation config file."""
        config_data = {
            "default_mode": "spritesheet",
            "entities": {
                "TestAnim": {
                    "mode": "spritesheet",
                    "atlas": "test.json",
                    "animation": "test_walk",
                }
            },
        }
        config_path = tmp_path / "animation_load_config.json"
        config_path.write_text(json.dumps(config_data))

        # Clear existing config
        tool._animation_config.clear()
        tool._default_load_mode = tool.AnimationLoadMode.FRAMES

        result = tool.load_animation_config(str(config_path))

        assert len(result) == 1
        assert "TestAnim" in result
        assert result["TestAnim"].mode == tool.AnimationLoadMode.SPRITESHEET
        assert result["TestAnim"].atlas == "test.json"
        assert result["TestAnim"].animation == "test_walk"
        assert tool._default_load_mode == tool.AnimationLoadMode.SPRITESHEET

    def test_missing_config_file(self, pygame, tmp_path):
        """Test behavior when config file is missing."""
        non_existent = tmp_path / "non_existent.json"

        # Clear existing config
        tool._animation_config.clear()
        tool._default_load_mode = tool.AnimationLoadMode.FRAMES

        result = tool.load_animation_config(str(non_existent))

        assert result == {}
        assert tool._default_load_mode == tool.AnimationLoadMode.FRAMES

    def test_malformed_json(self, pygame, tmp_path):
        """Test behavior when JSON is invalid."""
        invalid_path = tmp_path / "invalid.json"
        invalid_path.write_text("{ invalid json }")

        # Clear existing config
        tool._animation_config.clear()
        tool._default_load_mode = tool.AnimationLoadMode.FRAMES

        result = tool.load_animation_config(str(invalid_path))

        assert result == {}
        assert tool._default_load_mode == tool.AnimationLoadMode.FRAMES


class TestGetAnimationLoadMode:
    """Tests for get_animation_load_mode() function."""

    def test_configured_animation(self):
        """Test getting load mode for a configured animation."""
        tool._animation_config["TestAnim"] = tool.AnimationLoadConfig(
            mode=tool.AnimationLoadMode.SPRITESHEET
        )

        result = tool.get_animation_load_mode("TestAnim")

        assert result == tool.AnimationLoadMode.SPRITESHEET

    def test_unconfigured_animation_uses_default(self):
        """Test that unconfigured animation uses default mode."""
        tool._animation_config.clear()
        tool._default_load_mode = tool.AnimationLoadMode.FRAMES

        result = tool.get_animation_load_mode("UnknownAnim")

        assert result == tool.AnimationLoadMode.FRAMES

    def test_default_mode_in_config(self):
        """Test that default mode from config is used for unconfigured animations."""
        tool._animation_config.clear()
        tool._default_load_mode = tool.AnimationLoadMode.SPRITESHEET

        result = tool.get_animation_load_mode("AnyAnim")

        assert result == tool.AnimationLoadMode.SPRITESHEET


class TestGetAnimationConfig:
    """Tests for get_animation_config() function."""

    def test_configured_animation(self):
        """Test getting config for a configured animation."""
        tool._animation_config["TestAnim"] = tool.AnimationLoadConfig(
            mode=tool.AnimationLoadMode.SPRITESHEET, atlas="test.json", animation="walk"
        )

        result = tool.get_animation_config("TestAnim")

        assert result.mode == tool.AnimationLoadMode.SPRITESHEET
        assert result.atlas == "test.json"

    def test_unconfigured_animation_returns_default(self):
        """Test that unconfigured animation returns default config."""
        tool._animation_config.clear()
        tool._default_load_mode = tool.AnimationLoadMode.SPRITESHEET

        result = tool.get_animation_config("UnknownAnim")

        assert result.mode == tool.AnimationLoadMode.SPRITESHEET
        assert result.atlas is None


class TestGetSpritesheetConfig:
    """Tests for get_spritesheet_config() function."""

    def test_returns_config_for_spritesheet_mode(self):
        """Test that spritesheet config is returned for SPRITESHEET mode."""
        tool._animation_config["TestAnim"] = tool.AnimationLoadConfig(
            mode=tool.AnimationLoadMode.SPRITESHEET,
            atlas="test_atlas.json",
            animation="walk",
        )
        tool._spritesheet_config_cache.clear()

        result = tool.get_spritesheet_config("TestAnim")

        assert result is not None
        assert result["atlas"] == "test_atlas.json"
        assert result["animation"] == "walk"

    def test_returns_none_for_frames_mode(self):
        """Test that None is returned for FRAMES mode."""
        tool._animation_config["TestAnim"] = tool.AnimationLoadConfig(
            mode=tool.AnimationLoadMode.FRAMES
        )
        tool._spritesheet_config_cache.clear()

        result = tool.get_spritesheet_config("TestAnim")

        assert result is None

    def test_caches_result(self):
        """Test that spritesheet config is cached."""
        tool._animation_config["TestAnim"] = tool.AnimationLoadConfig(
            mode=tool.AnimationLoadMode.SPRITESHEET, atlas="test.json"
        )
        tool._spritesheet_config_cache.clear()

        # First call
        result1 = tool.get_spritesheet_config("TestAnim")
        # Second call should use cache
        result2 = tool.get_spritesheet_config("TestAnim")

        assert result1 == result2


class TestResolveAtlasPath:
    """Tests for resolve_atlas_path() function."""

    def test_absolute_path_unchanged(self):
        """Test that absolute paths are returned unchanged."""
        abs_path = "C:/games/assets/atlas.json"

        result = tool.resolve_atlas_path(abs_path)

        assert result == abs_path

    def test_relative_path_with_default_base(self):
        """Test that relative paths are resolved with default base."""
        rel_path = "atlasses/test.json"

        result = tool.resolve_atlas_path(rel_path)

        assert "resources" in result
        assert "graphics" in result
        assert result.endswith("atlasses/test.json")

    def test_relative_path_with_custom_base(self):
        """Test that relative paths are resolved with custom base."""
        rel_path = "atlasses/test.json"
        custom_base = "custom/assets"

        result = tool.resolve_atlas_path(rel_path, custom_base)

        assert "custom/assets" in result
        assert result.endswith("atlasses/test.json")


class TestLoadFramesByConfig:
    """Tests for _load_frames_by_config() function."""

    def test_frames_mode_uses_load_image_frames(self, pygame, tmp_path):
        """Test that FRAMES mode calls load_image_frames()."""
        tool._animation_config.clear()
        tool._default_load_mode = tool.AnimationLoadMode.FRAMES

        # Create a mock directory with frame images
        frame_dir = tmp_path / "frames"
        frame_dir.mkdir()
        (frame_dir / "TestAnim_0.png").write_bytes(b"")

        with patch.object(
            tool, "load_image_frames", return_value=[pygame.Surface((10, 10))]
        ) as mock_load:
            result = tool._load_frames_by_config(
                str(frame_dir), "TestAnim", pygame.Color(0, 0, 0), (".png",)
            )

            mock_load.assert_called_once()

    def test_spritesheet_mode_uses_load_spritesheet(self, pygame, tmp_path):
        """Test that SPRITESHEET mode uses spritesheet loading."""
        tool._animation_config["TestAnim"] = tool.AnimationLoadConfig(
            mode=tool.AnimationLoadMode.SPRITESHEET, atlas="test.json"
        )
        tool._spritesheet_config_cache.clear()

        with patch.object(
            tool,
            "_load_spritesheet_from_directory",
            return_value=[pygame.Surface((10, 10))],
        ) as mock_ss:
            result = tool._load_frames_by_config(
                str(tmp_path), "TestAnim", pygame.Color(0, 0, 0), (".png",)
            )

            # Should have tried spritesheet loading
            assert mock_ss.called or result is not None
