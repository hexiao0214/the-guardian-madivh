__author__ = "guardian_team"

import os
import sys
import json
import logging
from abc import abstractmethod
from enum import Enum
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List
import pygame as pg


class AnimationLoadMode(Enum):
    """Animation load mode enumeration.

    Defines how animation frames should be loaded:
    - FRAMES: Load from individual image files in directory (default)
    - SPRITESHEET: Load from spritesheet atlas
    """

    FRAMES = "frames"
    SPRITESHEET = "spritesheet"


@dataclass
class AnimationLoadConfig:
    """Configuration for a single animation's load mode.

    Attributes:
        mode: The load mode (FRAMES or SPRITESHEET)
        atlas: Path to spritesheet atlas file (for SPRITESHEET mode)
        animation: Animation sequence name in atlas (for SPRITESHEET mode)
    """

    mode: AnimationLoadMode = AnimationLoadMode.FRAMES
    atlas: Optional[str] = None
    animation: Optional[str] = None


# Global animation load configuration
_animation_config: Dict[str, AnimationLoadConfig] = {}
_default_load_mode: AnimationLoadMode = AnimationLoadMode.FRAMES


def load_animation_config(
    config_path: Optional[str] = None,
) -> Dict[str, AnimationLoadConfig]:
    """
    Load animation load configuration from JSON file.

    Args:
        config_path: Path to the animation_load_config.json file.
                    If None, uses default path 'source/data/entity/animation_load_config.json'

    Returns:
        dict: Dictionary mapping animation names to AnimationLoadConfig objects
    """
    global _animation_config, _default_load_mode

    if config_path is None:
        config_path = os.path.join(
            "source", "data", "entity", "animation_load_config.json"
        )

    try:
        if not os.path.exists(config_path):
            logger.warning(f"Animation load config file not found: {config_path}")
            logger.info("Using default load mode: FRAMES for all animations")
            return _animation_config

        with open(config_path, "r", encoding="utf-8") as f:
            config_data = json.load(f)

        # Parse default mode
        default_mode_str = config_data.get("default_mode", "frames")
        _default_load_mode = AnimationLoadMode(default_mode_str)

        # Parse entity configurations
        entities = config_data.get("entities", {})
        for entity_name, entity_config in entities.items():
            mode_str = entity_config.get("mode", "frames")
            try:
                mode = AnimationLoadMode(mode_str)
            except ValueError:
                logger.warning(
                    f"Invalid load mode '{mode_str}' for '{entity_name}', using FRAMES"
                )
                mode = AnimationLoadMode.FRAMES

            config = AnimationLoadConfig(
                mode=mode,
                atlas=entity_config.get("atlas"),
                animation=entity_config.get("animation"),
            )
            _animation_config[entity_name] = config

        logger.info(
            f"Loaded animation config: {len(_animation_config)} entities, default mode: {_default_load_mode.value}"
        )
        return _animation_config

    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse animation config JSON: {e}")
        logger.info("Using default load mode: FRAMES for all animations")
        return _animation_config
    except Exception as e:
        logger.error(f"Failed to load animation config: {e}")
        logger.info("Using default load mode: FRAMES for all animations")
        return _animation_config


def get_animation_load_mode(animation_name: str) -> AnimationLoadMode:
    """
    Get the load mode for a specific animation.

    Args:
        animation_name: Name of the animation

    Returns:
        AnimationLoadMode: The configured load mode, or default mode if not configured
    """
    if animation_name in _animation_config:
        return _animation_config[animation_name].mode
    return _default_load_mode


def get_animation_config(animation_name: str) -> AnimationLoadConfig:
    """
    Get the full load configuration for a specific animation.

    Args:
        animation_name: Name of the animation

    Returns:
        AnimationLoadConfig: The configured load config, or default config if not configured
    """
    if animation_name in _animation_config:
        return _animation_config[animation_name]
    return AnimationLoadConfig(mode=_default_load_mode)


# 配置日志
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("game_debug.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

if __name__ != "__main__":
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from source import constants as c


class State:
    def __init__(self):
        self.start_time = 0.0
        self.current_time = 0.0
        self.done = False
        self.next = None
        self.persist = {}

    @abstractmethod
    def startup(self, current_time, persist):
        pass

    def cleanup(self):
        self.done = False
        return self.persist

    @abstractmethod
    def update(self, surface, keys, current_time):
        pass


class Control:
    def __init__(self):
        self.screen = pg.display.get_surface()
        self.done = False
        self.clock = pg.time.Clock()
        self.fps = 60
        self.keys = pg.key.get_pressed()
        self.mouse_pos = None
        self.mouse_click = [False, False]
        self.current_time = 0.0
        self.state_dict = {}
        self.state_name = None
        self.state = None
        self.game_info = {c.CURRENT_TIME: 0.0, c.LEVEL_NUM: c.START_LEVEL_NUM}

    def setup_states(self, state_dict, start_state):
        self.state_dict = state_dict
        self.state_name = start_state
        self.state = self.state_dict[self.state_name]
        self.state.startup(self.current_time, self.game_info)

    def update(self):
        self.current_time = pg.time.get_ticks()
        if self.state.done:
            self.flip_state()
        self.state.update(
            self.screen, self.current_time, self.mouse_pos, self.mouse_click
        )
        self.mouse_pos = None
        self.mouse_click[0] = False
        self.mouse_click[1] = False

    def flip_state(self):
        previous, self.state_name = self.state_name, self.state.next
        persist = self.state.cleanup()
        self.state = self.state_dict[self.state_name]
        self.state.startup(self.current_time, persist)

    def event_loop(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.done = True
            elif event.type == pg.KEYDOWN:
                self.keys = pg.key.get_pressed()
            elif event.type == pg.KEYUP:
                self.keys = pg.key.get_pressed()
            elif event.type == pg.MOUSEBUTTONDOWN:
                self.mouse_pos = pg.mouse.get_pos()
                self.mouse_click[0], _, self.mouse_click[1] = pg.mouse.get_pressed()
                print("pos:", self.mouse_pos, " mouse:", self.mouse_click)

    def main(self):
        while not self.done:
            self.event_loop()
            self.update()
            pg.display.update()
            self.clock.tick(self.fps)
        print("game over")


def get_image(sheet, x, y, width, height, colorkey=c.BLACK, scale=1):
    image = pg.Surface([width, height])
    rect = image.get_rect()

    image.blit(sheet, (0, 0), (x, y, width, height))
    image.set_colorkey(colorkey)
    image = pg.transform.scale(
        image, (int(rect.width * scale), int(rect.height * scale))
    )
    return image


# Spritesheet atlas cache to avoid redundant JSON parsing
_sprite_atlas_cache: Dict[str, Dict] = {}

# Spritesheet config cache (animation_name -> atlas info)
_spritesheet_config_cache: Dict[str, Dict] = {}


def get_spritesheet_config(animation_name: str) -> Optional[Dict[str, Any]]:
    """
    Get the spritesheet configuration for a specific animation.

    Args:
        animation_name: Name of the animation

    Returns:
        dict: Dictionary with 'atlas' and 'animation' keys, or None if not configured for spritesheet
    """
    if animation_name in _spritesheet_config_cache:
        return _spritesheet_config_cache[animation_name]

    config = get_animation_config(animation_name)
    if config.mode == AnimationLoadMode.SPRITESHEET and config.atlas:
        result = {"atlas": config.atlas, "animation": config.animation}
        _spritesheet_config_cache[animation_name] = result
        return result

    return None


def resolve_atlas_path(atlas_path: str, base_dir: Optional[str] = None) -> str:
    """
    Resolve atlas file path relative to resources directory.

    Args:
        atlas_path: The atlas path from config (relative or absolute)
        base_dir: Base directory to resolve relative paths from (defaults to resources/graphics)

    Returns:
        str: Absolute path to the atlas file
    """
    if os.path.isabs(atlas_path):
        return atlas_path

    if base_dir is None:
        base_dir = os.path.join("resources", "graphics")

    return os.path.join(base_dir, atlas_path)


def load_spritesheet_atlas(atlas_path):
    """
    Load and parse a TexturePacker JSON Hash format spritesheet atlas.

    Args:
        atlas_path: Path to the JSON atlas file

    Returns:
        dict: Atlas data containing 'frames', 'animations', and 'meta' keys,
              or empty dict if loading fails
    """
    # Check cache first
    if atlas_path in _sprite_atlas_cache:
        logger.debug(f"Using cached atlas: {atlas_path}")
        return _sprite_atlas_cache[atlas_path]

    try:
        if not os.path.exists(atlas_path):
            logger.warning(f"Spritesheet atlas file not found: {atlas_path}")
            return {}

        with open(atlas_path, "r", encoding="utf-8") as f:
            atlas_data = json.load(f)

        # Validate required keys
        if "frames" not in atlas_data:
            logger.error(f"Invalid atlas format: missing 'frames' key in {atlas_path}")
            return {}

        # Cache the result
        _sprite_atlas_cache[atlas_path] = atlas_data
        logger.info(f"Loaded spritesheet atlas: {atlas_path}")
        return atlas_data

    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse atlas JSON: {atlas_path}, error: {e}")
        return {}
    except Exception as e:
        logger.error(f"Failed to load atlas: {atlas_path}, error: {e}")
        return {}


def load_spritesheet_frames(
    sheet, atlas, animation_name=None, colorkey=c.BLACK, scale=1
):
    """
    Extract individual frames from a spritesheet image based on atlas definitions.

    Args:
        sheet: The spritesheet pygame Surface
        atlas: The parsed atlas dictionary from load_spritesheet_atlas()
        animation_name: Name of the animation sequence to extract (optional)
        colorkey: Color key for transparency (default: BLACK)
        scale: Scale factor for the extracted frames (default: 1)

    Returns:
        list: List of pg.Surface objects for the extracted frames
    """
    if not atlas or "frames" not in atlas:
        logger.warning("Invalid atlas data provided to load_spritesheet_frames")
        return []

    frames = []

    # If animation_name is specified and atlas has animations, use it
    if animation_name and "animations" in atlas:
        frame_names = atlas["animations"].get(animation_name, [])
    else:
        # Extract all frames in order
        frame_names = list(atlas["frames"].keys())

    for frame_name in frame_names:
        frame_data = atlas["frames"].get(frame_name)
        if not frame_data:
            logger.warning(f"Frame '{frame_name}' not found in atlas")
            continue

        frame_rect = frame_data.get("frame", {})
        x = frame_rect.get("x", 0)
        y = frame_rect.get("y", 0)
        w = frame_rect.get("w", 0)
        h = frame_rect.get("h", 0)

        if w == 0 or h == 0:
            logger.warning(f"Invalid frame dimensions for '{frame_name}': {w}x{h}")
            continue

        # Use existing get_image function for extraction
        extracted = get_image(sheet, x, y, w, h, colorkey, scale)
        frames.append(extracted)

    if not frames:
        logger.warning(f"No frames extracted for animation: {animation_name}")

    return frames


def load_spritesheet_grid_frames(
    sheet,
    frame_width,
    frame_height,
    num_frames,
    colorkey=c.BLACK,
    scale=1,
    cols_per_row=None,
):
    """
    Extract frames from a spritesheet using uniform grid layout.

    Used when the atlas doesn't contain per-frame coordinates.
    Frames are extracted in row-major order.

    Args:
        sheet: The spritesheet pygame Surface
        frame_width: Width of each frame in pixels
        frame_height: Height of each frame in pixels
        num_frames: Total number of frames to extract
        colorkey: Color key for transparency (default: BLACK)
        scale: Scale factor for the extracted frames (default: 1)
        cols_per_row: Number of columns per row in the grid (auto-detected if None)

    Returns:
        list: List of pg.Surface objects for the extracted frames
    """
    if frame_width <= 0 or frame_height <= 0:
        logger.error(f"Invalid frame dimensions: {frame_width}x{frame_height}")
        return []

    frames = []
    sheet_width = sheet.get_width()
    sheet_height = sheet.get_height()

    # Auto-detect columns per row if not specified
    if cols_per_row is None:
        cols_per_row = sheet_width // frame_width

    if cols_per_row <= 0:
        logger.error(
            f"Cannot determine columns per row from width {sheet_width} and frame_width {frame_width}"
        )
        return []

    rows = sheet_height // frame_height

    for i in range(num_frames):
        row = i // cols_per_row
        col = i % cols_per_row

        # Check bounds
        if row >= rows:
            logger.warning(
                f"Frame index {i} exceeds spritesheet grid size ({rows} rows)"
            )
            break

        x = col * frame_width
        y = row * frame_height

        # Check bounds
        if x + frame_width > sheet_width or y + frame_height > sheet_height:
            logger.warning(f"Frame {i} at ({x}, {y}) exceeds spritesheet bounds")
            break

        extracted = get_image(sheet, x, y, frame_width, frame_height, colorkey, scale)
        frames.append(extracted)

    if not frames:
        logger.warning(
            f"No frames extracted from grid: {num_frames} frames of {frame_width}x{frame_height}"
        )

    return frames


def _find_spritesheet_atlas(directory, image_name):
    """
    Look for a spritesheet atlas file in the given directory.

    Searches for JSON files with names like:
    - {image_name}_atlas.json
    - {image_name}.json
    - atlas.json
    - spritesheet.json
    Or any .json file in the directory.

    Args:
        directory: Directory to search in
        image_name: Base image name to match

    Returns:
        str: Path to atlas file if found, None otherwise
    """
    # Possible atlas file names
    atlas_names = [
        f"{image_name}_atlas.json",
        f"{image_name}.json",
        "atlas.json",
        "spritesheet.json",
    ]

    for atlas_name in atlas_names:
        atlas_path = os.path.join(directory, atlas_name)
        if os.path.exists(atlas_path):
            return atlas_path

    # Also search for any .json file in the directory
    try:
        for filename in os.listdir(directory):
            if filename.endswith(".json"):
                return os.path.join(directory, filename)
    except OSError:
        pass

    return None


def _load_spritesheet_from_directory(directory, image_name, colorkey, accept):
    """
    Load frames from a spritesheet if an atlas is found in the directory.

    This is a helper function used by load_all_gfx() to automatically
    detect and load spritesheet resources.

    Args:
        directory: Directory containing spritesheet image and atlas
        image_name: Base image name
        colorkey: Color key for transparency
        accept: Tuple of accepted image extensions

    Returns:
        list: List of pg.Surface frames, or None if no atlas found
    """
    atlas_path = _find_spritesheet_atlas(directory, image_name)
    if not atlas_path:
        return None

    # Try to find the spritesheet image
    sprite_image = None
    atlas_dir = os.path.dirname(atlas_path)

    for ext in accept:
        possible_names = [
            image_name + ext,
            os.path.basename(atlas_path).replace(".json", ext),
            "spritesheet" + ext,
        ]
        for name in possible_names:
            img_path = os.path.join(atlas_dir, name)
            if os.path.exists(img_path):
                try:
                    sprite_image = pg.image.load(img_path)
                    if sprite_image.get_alpha():
                        sprite_image = sprite_image.convert_alpha()
                    else:
                        sprite_image = sprite_image.convert()
                    break
                except pg.error:
                    continue

    if sprite_image is None:
        logger.warning(f"No spritesheet image found for atlas: {atlas_path}")
        return None

    # Parse atlas and extract frames
    atlas = load_spritesheet_atlas(atlas_path)
    if not atlas:
        return None

    frames = load_spritesheet_frames(sprite_image, atlas, colorkey=colorkey, scale=1)
    return frames if frames else None


def _load_frames_by_config(directory, image_name, colorkey, accept):
    """
    Load animation frames based on configuration.

    Checks the animation load configuration for the specified animation name
    and uses the appropriate loading method.

    Args:
        directory: Directory containing the animation resources
        image_name: Name of the animation
        colorkey: Color key for transparency
        accept: Tuple of accepted image extensions

    Returns:
        list: List of pg.Surface frames, or None if loading fails
    """
    load_mode = get_animation_load_mode(image_name)

    if load_mode == AnimationLoadMode.SPRITESHEET:
        # Check if there's explicit spritesheet config
        sprite_config = get_spritesheet_config(image_name)
        if sprite_config and sprite_config.get("atlas"):
            atlas_path = resolve_atlas_path(
                sprite_config["atlas"], os.path.dirname(directory)
            )
            if os.path.exists(atlas_path):
                # Load from configured spritesheet
                try:
                    sprite_image = pg.image.load(atlas_path.replace(".json", ".png"))
                    if sprite_image.get_alpha():
                        sprite_image = sprite_image.convert_alpha()
                    else:
                        sprite_image = sprite_image.convert()

                    atlas = load_spritesheet_atlas(atlas_path)
                    if atlas:
                        animation_name = sprite_config.get("animation")
                        frames = load_spritesheet_frames(
                            sprite_image,
                            atlas,
                            animation_name,
                            colorkey=colorkey,
                            scale=1,
                        )
                        if frames:
                            logger.debug(
                                f"Loaded '{image_name}' from configured spritesheet: {atlas_path}"
                            )
                            return frames
                except pg.error as e:
                    logger.warning(
                        f"Failed to load spritesheet for '{image_name}': {e}"
                    )

        # Fallback: try auto-detection in directory
        frames = _load_spritesheet_from_directory(
            directory, image_name, colorkey, accept
        )
        if frames:
            return frames

    # Default: load from individual frames
    frames = load_image_frames(directory, image_name, colorkey, accept)
    return frames


def load_image_frames(directory, image_name, colorkey, accept):
    frame_list = []
    tmp = {}
    index_start = len(image_name) + 1
    frame_num = 0
    try:
        for pic in os.listdir(directory):
            name, ext = os.path.splitext(pic)
            if ext.lower() in accept:
                try:
                    index = int(name[index_start:])
                    img = pg.image.load(os.path.join(directory, pic))
                    if img.get_alpha():
                        img = img.convert_alpha()
                    else:
                        img = img.convert()
                        img.set_colorkey(colorkey)
                    tmp[index] = img
                    frame_num += 1
                except ValueError as e:
                    # 文件名格式不正确，跳过该文件
                    logger.warning(
                        f"跳过文件 {pic}: 文件名格式不正确 (需要 {image_name}_N.png 格式)"
                    )
                    continue
                except pg.error as e:
                    logger.warning(f"跳过文件 {pic}: 加载图片失败 - {e}")
                    continue

        for i in range(frame_num):
            frame_list.append(tmp[i])

        if not frame_list:
            logger.warning(
                f"警告: 未能加载任何帧 - 目录: {directory}, 图像名: {image_name}"
            )

        return frame_list
    except Exception as e:
        logger.error(
            f"加载图片帧失败 - 目录: {directory}, 图像名: {image_name}, 错误: {e}"
        )
        return []


def load_all_gfx(directory, colorkey=c.WHITE, accept=(".png", ".jpg", ".bmp", ".gif")):
    graphics = {}
    loaded_count = 0
    failed_count = 0

    try:
        for name1 in os.listdir(directory):
            dir1 = os.path.join(directory, name1)
            if os.path.isdir(dir1):
                for name2 in os.listdir(dir1):
                    dir2 = os.path.join(dir1, name2)
                    if os.path.isdir(dir2):
                        for name3 in os.listdir(dir2):
                            dir3 = os.path.join(dir2, name3)
                            if os.path.isdir(dir3):
                                image_name, _ = os.path.splitext(name3)
                                # Load based on configuration
                                frames = _load_frames_by_config(
                                    dir3, image_name, colorkey, accept
                                )
                                if frames:
                                    graphics[image_name] = frames
                                    loaded_count += 1
                                else:
                                    failed_count += 1
                            else:
                                image_name, _ = os.path.splitext(name2)
                                # Load based on configuration
                                frames = _load_frames_by_config(
                                    dir2, image_name, colorkey, accept
                                )
                                if frames:
                                    graphics[image_name] = frames
                                    loaded_count += 1
                                else:
                                    failed_count += 1
                                break
                    else:
                        name, ext = os.path.splitext(name2)
                        if ext.lower() in accept:
                            try:
                                img = pg.image.load(dir2)
                                if img.get_alpha():
                                    img = img.convert_alpha()
                                else:
                                    img = img.convert()
                                    img.set_colorkey(colorkey)
                                graphics[name] = img
                                loaded_count += 1
                            except pg.error as e:
                                logger.warning(f"加载单张图片失败: {name2} - {e}")
                                failed_count += 1
    except Exception as e:
        logger.error(f"加载图形资源目录失败: {directory}, 错误: {e}")

    logger.info(f"图形加载完成: 成功加载 {loaded_count} 个资源, 失败 {failed_count} 个")
    return graphics


def loadCreatureImageRect():
    """
    Load creature image rect configuration from creature.json.

    Returns:
        dict: Image rect data from 'alliance_image_rect' key
    """
    file_path = os.path.join("source", "data", "entity", "creature.json")
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get(c.ALLIANCE_IMAGE_RECT, {})


def loadEnemyImageRect():
    """
    Load enemy image rect configuration from enemy.json.

    Returns:
        dict: Image rect data from 'horde_image_rect' key
    """
    file_path = os.path.join("source", "data", "entity", "enemy.json")
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get(c.HORDE_IMAGE_RECT, {})


def loadEntitySpritesheetConfig(entity_type="creature"):
    """
    Load spritesheet atlas configuration for an entity type.

    Supports spritesheet_atlas section in entity JSON files.

    Args:
        entity_type: 'creature' or 'enemy'

    Returns:
        dict: Spritesheet configuration dictionary, or empty dict if not found
    """
    if entity_type == "creature":
        file_path = os.path.join("source", "data", "entity", "creature.json")
    else:
        file_path = os.path.join("source", "data", "entity", "enemy.json")

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("spritesheet_atlas", {})
    except (json.JSONDecodeError, IOError) as e:
        logger.warning(f"Failed to load spritesheet config for {entity_type}: {e}")
        return {}


pg.init()
pg.display.set_caption(c.ORIGINAL_CAPTION)
SCREEN = pg.display.set_mode(c.SCREEN_SIZE)

# Load animation load configuration first (before loading graphics)
ANIMATION_LOAD_CONFIG = load_animation_config()

GFX = load_all_gfx(os.path.join("resources", "graphics"))
CREATURE_RECT = loadCreatureImageRect()
ENEMY_RECT = loadEnemyImageRect()

# Spritesheet configuration (for explicit spritesheet loading)
CREATURE_SPRITESHEET_CONFIG = loadEntitySpritesheetConfig("creature")
ENEMY_SPRITESHEET_CONFIG = loadEntitySpritesheetConfig("enemy")

# 向后兼容别名
PLANT_RECT = CREATURE_RECT  # 原名
ALLIANCE_RECT = CREATURE_RECT  # 新名
ZOMBIE_RECT = ENEMY_RECT  # 原名
HORDE_RECT = ENEMY_RECT  # 新名
