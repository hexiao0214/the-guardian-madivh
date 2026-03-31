## 1. Core Types and Enums

- [x] 1.1 Define `AnimationLoadMode` enum with `FRAMES` and `SPRITESHEET` values
- [x] 1.2 Define `AnimationLoadConfig` dataclass for per-animation configuration
- [x] 1.3 Add `AnimationLoadConfigLoader` class for loading configuration

## 2. Configuration Loading

- [x] 2.1 Create `animation_load_config.json` schema file in `source/data/`
- [x] 2.2 Implement `load_animation_config()` function to parse JSON config
- [x] 2.3 Implement `get_animation_load_mode()` function for runtime lookup
- [x] 2.4 Handle missing config file gracefully (default to FRAMES)

## 3. Atlas Reference Support

- [x] 3.1 Add `get_spritesheet_config()` function to retrieve atlas reference
- [x] 3.2 Implement atlas path resolution relative to resources directory
- [x] 3.3 Add atlas caching mechanism with `_atlas_cache` dict

## 4. Integration with load_all_gfx

- [x] 4.1 Modify `load_all_gfx()` to check animation load mode before loading
- [x] 4.2 Add conditional logic: if mode is FRAMES use `load_image_frames()`, if SPRITESHEET use `load_spritesheet_frames()`
- [x] 4.3 Update `loadCreatureImageRect()` to return load config alongside rect data
- [x] 4.4 Update `loadEnemyImageRect()` to return load config alongside rect data

## 5. Testing

- [x] 5.1 Write unit tests for `AnimationLoadMode` enum values
- [x] 5.2 Write unit tests for `load_animation_config()` with valid config
- [x] 5.3 Write unit tests for `load_animation_config()` with missing file
- [x] 5.4 Write unit tests for `get_animation_load_mode()` with explicit and default modes
- [x] 5.5 Write unit tests for condition-based loading selection

## 6. Documentation

- [x] 6.1 Add docstring documentation to all new functions and classes
- [x] 6.2 Create example `animation_load_config.json` in `docs/`
