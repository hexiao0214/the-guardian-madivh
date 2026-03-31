"""
Unit tests for spritesheet loading functionality in tool module.

Tests cover:
- load_spritesheet_atlas() - JSON atlas parsing
- load_spritesheet_frames() - Frame extraction from spritesheet
- load_spritesheet_grid_frames() - Grid-based frame extraction
- Atlas caching mechanism
"""

import json
import os
import tempfile
import pytest
from unittest.mock import patch, MagicMock

from source import tool


class TestLoadSpritesheetAtlas:
    """Tests for load_spritesheet_atlas() function."""

    def test_load_valid_json_hash_atlas(self, pygame, tmp_path):
        """Test loading a valid TexturePacker JSON Hash format atlas."""
        # Create a test atlas file
        atlas_data = {
            "frames": {
                "frame_0.png": {"frame": {"x": 0, "y": 0, "w": 64, "h": 64}},
                "frame_1.png": {"frame": {"x": 64, "y": 0, "w": 64, "h": 64}},
            },
            "animations": {"idle": ["frame_0.png", "frame_1.png"]},
            "meta": {"image": "spritesheet.png", "size": {"w": 128, "h": 64}},
        }
        atlas_path = tmp_path / "test_atlas.json"
        atlas_path.write_text(json.dumps(atlas_data))

        # Load and verify
        result = tool.load_spritesheet_atlas(str(atlas_path))

        assert "frames" in result
        assert "frame_0.png" in result["frames"]
        assert result["frames"]["frame_0.png"]["frame"]["x"] == 0

    def test_handle_missing_atlas_file(self, pygame, tmp_path):
        """Test behavior when atlas file does not exist."""
        non_existent_path = tmp_path / "non_existent.json"

        result = tool.load_spritesheet_atlas(str(non_existent_path))

        assert result == {}

    def test_handle_malformed_json(self, pygame, tmp_path):
        """Test behavior when JSON is invalid or corrupted."""
        invalid_path = tmp_path / "invalid.json"
        invalid_path.write_text("{ invalid json content }")

        result = tool.load_spritesheet_atlas(str(invalid_path))

        assert result == {}

    def test_atlas_caching(self, pygame, tmp_path, tool_module):
        """Test that atlas is cached after first load."""
        atlas_data = {
            "frames": {"frame_0.png": {"frame": {"x": 0, "y": 0, "w": 64, "h": 64}}}
        }
        atlas_path = tmp_path / "cached_atlas.json"
        atlas_path.write_text(json.dumps(atlas_data))

        # Clear cache first
        tool_module._sprite_atlas_cache.clear()

        # First load
        result1 = tool_module.load_spritesheet_atlas(str(atlas_path))
        assert str(atlas_path) in tool_module._sprite_atlas_cache

        # Modify file (should still return cached)
        atlas_data["frames"]["modified"] = {"frame": {"x": 0, "y": 0, "w": 64, "h": 64}}
        atlas_path.write_text(json.dumps(atlas_data))

        result2 = tool_module.load_spritesheet_atlas(str(atlas_path))
        assert "modified" not in result2.get("frames", {})  # Should still be cached


class TestLoadSpritesheetFrames:
    """Tests for load_spritesheet_frames() function."""

    def test_extract_frames_by_animation_name(self, pygame):
        """Test extracting frames using animation sequence name."""
        # Create a mock spritesheet surface
        sheet = pygame.Surface((128, 64))
        sheet.fill((255, 0, 0))  # Red for visibility

        # Create atlas with animation
        atlas = {
            "frames": {
                "idle_0.png": {"frame": {"x": 0, "y": 0, "w": 64, "h": 64}},
                "idle_1.png": {"frame": {"x": 64, "y": 0, "w": 64, "h": 64}},
                "walk_0.png": {"frame": {"x": 0, "y": 0, "w": 64, "h": 64}},
            },
            "animations": {"idle": ["idle_0.png", "idle_1.png"]},
        }

        frames = tool.load_spritesheet_frames(sheet, atlas, animation_name="idle")

        assert len(frames) == 2

    def test_extract_all_frames_without_animation(self, pygame):
        """Test extracting all frames when no animation specified."""
        sheet = pygame.Surface((128, 64))
        atlas = {
            "frames": {
                "frame_0.png": {"frame": {"x": 0, "y": 0, "w": 64, "h": 64}},
                "frame_1.png": {"frame": {"x": 64, "y": 0, "w": 64, "h": 64}},
            }
        }

        frames = tool.load_spritesheet_frames(sheet, atlas)

        assert len(frames) == 2

    def test_empty_atlas_returns_empty_list(self, pygame):
        """Test that empty atlas returns empty list."""
        frames = tool.load_spritesheet_frames(pygame.Surface((64, 64)), {})

        assert frames == []

    def test_invalid_frame_data_skipped(self, pygame):
        """Test that frames with invalid data are skipped."""
        sheet = pygame.Surface((128, 64))
        atlas = {
            "frames": {
                "valid.png": {"frame": {"x": 0, "y": 0, "w": 64, "h": 64}},
                "invalid.png": {"frame": {"x": 0, "y": 0, "w": 0, "h": 0}},  # Invalid
            }
        }

        frames = tool.load_spritesheet_frames(sheet, atlas)

        assert len(frames) == 1


class TestLoadSpritesheetGridFrames:
    """Tests for load_spritesheet_grid_frames() function."""

    def test_grid_frame_extraction(self, pygame):
        """Test extracting frames using grid layout."""
        # Create a 128x64 spritesheet (2 columns, 1 row, each frame 64x64)
        sheet = pygame.Surface((128, 64))
        sheet.fill((255, 0, 0))

        frames = tool.load_spritesheet_grid_frames(
            sheet, frame_width=64, frame_height=64, num_frames=2
        )

        assert len(frames) == 2

    def test_auto_detect_columns(self, pygame):
        """Test that columns per row are auto-detected."""
        # 256x64 spritesheet (4 columns)
        sheet = pygame.Surface((256, 64))
        sheet.fill((0, 255, 0))

        frames = tool.load_spritesheet_grid_frames(
            sheet, frame_width=64, frame_height=64, num_frames=4
        )

        assert len(frames) == 4

    def test_invalid_dimensions_return_empty(self, pygame):
        """Test that invalid frame dimensions return empty list."""
        sheet = pygame.Surface((64, 64))

        frames = tool.load_spritesheet_grid_frames(
            sheet, frame_width=0, frame_height=64, num_frames=1
        )

        assert frames == []

    def test_bounds_checking(self, pygame):
        """Test that out-of-bounds frames are not extracted."""
        # Small spritesheet, request more frames than available
        sheet = pygame.Surface((64, 64))  # Only 1 frame available

        frames = tool.load_spritesheet_grid_frames(
            sheet, frame_width=64, frame_height=64, num_frames=10
        )

        assert len(frames) == 1  # Only 1 frame extracted


class TestFindSpritesheetAtlas:
    """Tests for _find_spritesheet_atlas() helper function."""

    def test_finds_atlas_with_suffix(self, tmp_path):
        """Test finding atlas file with _atlas suffix."""
        image_dir = tmp_path / "images"
        image_dir.mkdir()
        (image_dir / "character_atlas.json").touch()

        result = tool._find_spritesheet_atlas(str(image_dir), "character")

        assert result is not None
        assert result.endswith("character_atlas.json")

    def test_finds_any_json_file(self, tmp_path):
        """Test finding any JSON file in directory."""
        image_dir = tmp_path / "images"
        image_dir.mkdir()
        (image_dir / "some_atlas.json").touch()

        result = tool._find_spritesheet_atlas(str(image_dir), "character")

        assert result is not None

    def test_returns_none_when_no_atlas(self, tmp_path):
        """Test that None is returned when no atlas found."""
        image_dir = tmp_path / "images"
        image_dir.mkdir()

        result = tool._find_spritesheet_atlas(str(image_dir), "character")

        assert result is None


class TestLoadSpritesheetFromDirectory:
    """Tests for _load_spritesheet_from_directory() function."""

    def test_loads_spritesheet_with_atlas(self, pygame, tmp_path):
        """Test loading spritesheet when atlas and image exist."""
        import pygame as pg_module

        # Create atlas
        atlas_data = {
            "frames": {"frame_0.png": {"frame": {"x": 0, "y": 0, "w": 32, "h": 32}}}
        }
        (tmp_path / "test_atlas.json").write_text(json.dumps(atlas_data))

        # Create spritesheet image
        sheet = pg_module.Surface((32, 32))
        sheet.fill((0, 0, 255))
        pg_module.image.save(sheet, str(tmp_path / "test.png"))

        frames = tool._load_spritesheet_from_directory(
            str(tmp_path), "test", pg_module.Color(0, 0, 0), (".png",)
        )

        assert frames is not None
        assert len(frames) >= 1

    def test_returns_none_when_no_atlas(self, pygame, tmp_path):
        """Test that None is returned when no atlas exists."""
        # Create directory without atlas
        image_dir = tmp_path / "images"
        image_dir.mkdir()

        result = tool._load_spritesheet_from_directory(
            str(image_dir), "character", pygame.Color(0, 0, 0), (".png",)
        )

        assert result is None


class TestEntitySpritesheetConfig:
    """Tests for spritesheet configuration loading."""

    def test_loadEntitySpritesheetConfig_returns_dict(self, tool_module):
        """Test that loadEntitySpritesheetConfig returns a dictionary."""
        config = tool_module.loadEntitySpritesheetConfig("creature")

        assert isinstance(config, dict)
