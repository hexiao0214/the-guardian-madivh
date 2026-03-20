## 1. Create TestHelper Module

- [x] 1.1 Create source/testing/ directory
- [x] 1.2 Create test_helper.py with TestHelper class skeleton
- [x] 1.3 Add __init__.py to source/testing/

## 2. Implement Core click_position Method

- [x] 2.1 Implement click_position() to simulate mouse click at coordinates
- [x] 2.2 Connect click_position() to level.menubar.checkCardClick()
- [x] 2.3 Handle drag_plant state and plant placement

## 3. Implement click_card Method

- [x] 3.1 Calculate card position from index using menubar constants
- [x] 3.2 Call checkCardClick() with calculated position
- [x] 3.3 Return boolean success status

## 4. Implement place_plant Helper

- [x] 4.1 Find card matching plant_name from menubar
- [x] 4.2 Select the card and place plant at grid position
- [x] 4.3 Calculate screen position from grid_x, grid_y

## 5. Implement collect_sun Helper

- [x] 5.1 Iterate through level.mana_group
- [x] 5.2 Call sun.checkCollision() for each sun
- [x] 5.3 Return count of collected sun

## 6. Create Usage Examples

- [x] 6.1 Add docstrings and type hints
- [x] 6.2 Create example showing basic plant placement
- [x] 6.3 Add comments explaining the API
