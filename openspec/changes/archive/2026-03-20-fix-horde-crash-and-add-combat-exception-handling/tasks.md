## 1. Fix Enemy JSON Configuration

- [x] 1.1 Update enemy.json: rename "Goblin" keys to "Grunt" (walk, attack, losthead, die frames)
- [x] 1.2 Verify all horde types have matching keys between constants.py and enemy.json
- [x] 1.3 Add BoomDie key to enemy.json if missing

## 2. Add Frame Loading Error Handling in horde.py

- [x] 2.1 Modify Horde.loadFrames() to check if GFX key exists before accessing
- [x] 2.2 Add try/catch around frame_list[0].get_rect() to handle empty lists
- [x] 2.3 Add logging for missing GFX resources at WARNING level
- [x] 2.4 Add logging for empty frame lists at WARNING level
- [x] 2.5 Add frame validation before accessing frames in animation()

## 3. Add Combat Exception Handling in level.py

- [x] 3.1 Wrap zombie_groups[i].update() in try/catch with entity logging
- [x] 3.2 Wrap plant_groups[i].update() in try/catch with entity logging
- [x] 3.3 Wrap checkBulletCollisions() in try/catch
- [x] 3.4 Wrap checkZombieCollisions() in try/catch
- [x] 3.5 Wrap createZombie() in try/catch with full stack trace logging
- [x] 3.6 Add entity context logging (name, type, state, health) in catch blocks

## 4. Testing and Verification

- [ ] 4.1 Run game with level_0.json to verify Grunt spawns without crash
- [ ] 4.2 Test all horde types spawn correctly (Normal, Conehead, Buckethead, Flag, Newspaper)
- [ ] 4.3 Verify error logging works when intentionally missing resources
- [ ] 4.4 Verify game continues running after entity errors
