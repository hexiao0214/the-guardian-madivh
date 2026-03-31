## 1. Core Spritesheet Functions

- [x] 1.1 Add `load_spritesheet_atlas()` function to parse TexturePacker JSON Hash format
- [x] 1.2 Add `load_spritesheet_frames()` function to extract frames from spritesheet using atlas
- [x] 1.3 Add atlas caching mechanism with `_sprite_atlas_cache` dict
- [x] 1.4 Implement grid-based frame extraction when atlas lacks per-frame coordinates

## 2. Integration with load_all_gfx

- [x] 2.1 Detect `.json` atlas files alongside frame directories in `load_all_gfx()`
- [x] 2.2 Add logic to prefer spritesheet atlas when both formats exist
- [x] 2.3 Add fallback to traditional frame loading when no atlas available

## 3. JSON Configuration Support

- [x] 3.1 Extend `loadCreatureImageRect()` to return spritesheet config alongside rect data
- [x] 3.2 Extend `loadEnemyImageRect()` to return spritesheet config alongside rect data
- [x] 3.3 Add `spritesheet_atlas` section parsing to entity JSON loaders

## 4. Testing

- [x] 4.1 Write unit tests for `load_spritesheet_atlas()` with valid JSON
- [x] 4.2 Write unit tests for `load_spritesheet_atlas()` with missing file
- [x] 4.3 Write unit tests for `load_spritesheet_atlas()` with malformed JSON
- [x] 4.4 Write unit tests for `load_spritesheet_frames()` frame extraction
- [x] 4.5 Write integration test for spritesheet loading in `load_all_gfx()`

## 5. Documentation

- [x] 5.1 Add docstring documentation to all new functions
- [x] 5.2 Create example JSON atlas format in docs/spritesheet-example.json
