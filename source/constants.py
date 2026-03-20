__author__ = "guardian_team"

# ===========================================
# 游戏配置常量 - 魔兽风格主题
# ===========================================

START_LEVEL_NUM = 1

# 游戏标题 - 魔兽风格
ORIGINAL_CAPTION = "Guardian Magic World"

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_SIZE = (SCREEN_WIDTH, SCREEN_HEIGHT)

GRID_X_LEN = 9
GRID_Y_LEN = 5
GRID_X_SIZE = 80
GRID_Y_SIZE = 100


WHITE = (255, 255, 255)
NAVYBLUE = (60, 60, 100)
SKY_BLUE = (39, 145, 251)
BLACK = (0, 0, 0)
LIGHTYELLOW = (234, 233, 171)
RED = (255, 0, 0)
PURPLE = (255, 0, 255)
GOLD = (255, 215, 0)
GREEN = (0, 255, 0)

SIZE_MULTIPLIER = 1.3

# ===========================================
# 联盟与部落基础类定义
# ===========================================
ALLIANCE = "Alliance"  # 联盟基础类 (原Plant)
HORDE = "Horde"  # 部落基础类 (原Zombie)
ALLIANCE_HEALTH = 5  # 联盟生物基础生命值 (原PLANT_HEALTH)
PLANT_HEALTH = ALLIANCE_HEALTH  # 向后兼容

# GAME INFO DICTIONARY KEYS
CURRENT_TIME = "current time"
LEVEL_NUM = "level num"

# STATES FOR ENTIRE GAME
MAIN_MENU = "main menu"
LOAD_SCREEN = "load screen"
GAME_LOSE = "game lose"
GAME_VICTORY = "game victory"
LEVEL = "level"

MAIN_MENU_IMAGE = "MainMenu"
OPTION_ADVENTURE = "Adventure"
GAME_LOOSE_IMAGE = "GameLoose"
GAME_VICTORY_IMAGE = "GameVictory"

# MAP COMPONENTS
BACKGROUND_NAME = "Background"
BACKGROUND_TYPE = "background_type"
INIT_ENERGY_NAME = "init_mana_value"  # 魔力值
INIT_MANA_NAME = INIT_ENERGY_NAME  # 向后兼容
# 部落列表 (原ZOMBIE_LIST)
HORDE_LIST = "horde_list"
ZOMBIE_LIST = HORDE_LIST  # 向后兼容

MAP_EMPTY = 0
MAP_EXIST = 1

BACKGROUND_OFFSET_X = 220
MAP_OFFSET_X = 35
MAP_OFFSET_Y = 100

# MENUBAR
CHOOSEBAR_TYPE = "choosebar_type"
CHOOSEBAR_STATIC = 0
CHOOSEBAR_MOVE = 1
CHOSSEBAR_BOWLING = 2
MENUBAR_BACKGROUND = "ChooserBackground"
MOVEBAR_BACKGROUND = "MoveBackground"
PANEL_BACKGROUND = "PanelBackground"
START_BUTTON = "StartButton"
CARD_POOL = "card_pool"

MOVEBAR_CARD_FRESH_TIME = 6000
CARD_MOVE_TIME = 60

# ===========================================
# 联盟生物图片矩形 (原PLANT_IMAGE_RECT)
ALLIANCE_IMAGE_RECT = "alliance_image_rect"
PLANT_IMAGE_RECT = ALLIANCE_IMAGE_RECT  # 向后兼容
CAR = "car"

# 魔力 - 替代阳光
MANA = "Mana"
ENERGY = MANA  # 向后兼容

# ===========================================
# 魔法法师定义 - 联盟攻击型
# ===========================================
MAGE = "Mage"  # 法师 (原ArcaneShooter)
ICE_MAGE = "IceMage"  # 冰霜法师
FIRE_MAGE = "FireMage"  # 火焰法师 (原ArcaneRepeater)
ARCANE_MAGE = "ArcaneMage"  # 奥术法师 (原ArcaneTriple)

# 向后兼容别名
ARCANE_SHOOTER = MAGE
ARCANE_REPEATER = FIRE_MAGE
ARCANE_TRIPLE = ARCANE_MAGE

# 魔法生物 - 生产型
MYSTIC_FLOWER = "MysticFlower"  # 神秘之花 (替代向日葵)
MYSTIC_SHROOM = "MysticShroom"  # 神秘蘑菇 (替代阳光菇)

# 魔法生物 - 防御型
STONE_GOLEM = "StoneGolem"  # 石头傀儡 (替代坚果墙)
THORN_BUSH = "ThornBush"  # 荆棘丛 (替代地刺)
CRYSTAL_GUARDIAN = "CrystalGuardian"  # 水晶守卫 (替代红坚果滚球)

# 魔法生物 - 爆炸型
FIRE_BLAST = "FireBlast"  # 火焰爆发 (替代樱桃炸弹)
LAVA_BURST = "LavaBurst"  # 熔岩爆发 (替代火爆辣椒)
MINE_TRAP = "MineTrap"  # 陷阱地雷 (替代土豆雷)

# 魔法生物 - 特殊型
SQUASH_SPIRIT = "SquashSpirit"  # 压榨精灵 (替代窝瓜)
FEAR_SHROOM = "FearShroom"  # 恐惧蘑菇 (替代窝瓜)
TIME_STOPPER = "TimeStopper"  # 时间停止者 (替代寒冰菇)
HYPNO_SPHERE = "HypnoSphere"  # 催眠球 (替代催眠蘑菇)

# 魔法生物 - 载具型
GOLEM_BOWLING = "GolemBowling"  # 傀儡滚球 (替代坚果滚球)

# 魔法生物 - 低级/夜间型
PUFF_MYSTERY = "PuffMystery"  # 谜之雾气 (替代小喷菇)
SCAREDY_MYSTIC = "ScaredyMystic"  # 胆怯者 (替代窝瓜)

# 图片名称
CHERRY_BOOM_IMAGE = "Boom"

# 魔法生物属性
PLANT_HEALTH = 5
STONE_GOLEM_HEALTH = 30
STONE_GOLEM_CRACKED1_HEALTH = 20
STONE_GOLEM_CRACKED2_HEALTH = 10
GOLEM_BOWLING_DAMAGE = 10

# 能量产出
PRODUCE_ENERGY_INTERVAL = 7000
FLOWER_ENERGY_INTERVAL = 22000
ENERGY_LIVE_TIME = 7000
ENERGY_VALUE = 25

ICE_SLOW_TIME = 2000
FREEZE_TIME = 7500
ICETRAP = "IceTrap"

# ===========================================
# 联盟法师卡片定义
# ===========================================
CARD_MAGE = "card_mage"
CARD_FIRE_MAGE = "card_firemage"
CARD_ARCANE_MAGE = "card_arcanemage"
CARD_ICE_MAGE = "card_icemage"
CARD_STONE_GOLEM = "card_stonegolem"
CARD_FIRE_BLAST = "card_fireblast"
CARD_MYSTIC_FLOWER = "card_mysticflower"
CARD_PUFF_MYSTERY = "card_puffmystery"
CARD_MINE_TRAP = "card_minetrap"
CARD_SQUASH_SPIRIT = "card_squashspirit"
CARD_THORN_BUSH = "card_thornbush"
CARD_LAVA_BURST = "card_lavaburst"
CARD_SCAREDY_MYSTIC = "card_scaredymystic"
CARD_MYSTIC_SHROOM = "card_mysticshroom"
CARD_TIME_STOPPER = "card_timestopper"
CARD_HYPNO_SPHERE = "card_hypnosphere"
CARD_CRYSTAL_GUARDIAN = "card_crystalguardian"

# 向后兼容别名
CARD_ARCANE_SHOOTER = CARD_MAGE
CARD_ARCANE_REPEATER = CARD_FIRE_MAGE
CARD_ARCANE_TRIPLE = CARD_ARCANE_MAGE

# ===========================================
# 魔法弹投射物定义
# ===========================================
MAGICBOLT_ARCANE = "ArcaneNormal"  # 奥术弹
MAGICBOLT_ARCANE_ICE = "ArcaneIce"  # 冰霜奥术弹
MAGICBOLT_MYSTERY = "MagicBoltMystery"  # 神秘弹 (原BulletMystery)
MAGICBOLT_DAMAGE_NORMAL = 1

# 向后兼容别名
BULLET_ARCANE = MAGICBOLT_ARCANE
BULLET_ARCANE_ICE = MAGICBOLT_ARCANE_ICE
BULLET_MYSTERY = MAGICBOLT_MYSTERY
BULLET_PEA = MAGICBOLT_ARCANE
BULLET_PEA_ICE = MAGICBOLT_ARCANE_ICE
BULLET_MUSHROOM = MAGICBOLT_MYSTERY

# 向后兼容的旧常量 - 更新为MANA
MANA_VALUE = ENERGY_VALUE
MANA_LIVE_TIME = ENERGY_LIVE_TIME
PRODUCE_MANA_INTERVAL = PRODUCE_ENERGY_INTERVAL
FLOWER_MANA_INTERVAL = FLOWER_ENERGY_INTERVAL

# 旧常量别名（向后兼容）
SUN_VALUE = MANA_VALUE
SUN_LIVE_TIME = MANA_LIVE_TIME
PRODUCE_SUN_INTERVAL = PRODUCE_MANA_INTERVAL
FLOWER_SUN_INTERVAL = FLOWER_MANA_INTERVAL

WALLNUT_HEALTH = STONE_GOLEM_HEALTH
WALLNUT_CRACKED1_HEALTH = STONE_GOLEM_CRACKED1_HEALTH
WALLNUT_CRACKED2_HEALTH = STONE_GOLEM_CRACKED2_HEALTH
WALLNUT_BOWLING_DAMAGE = GOLEM_BOWLING_DAMAGE
BULLET_PEA = BULLET_ARCANE
BULLET_PEA_ICE = BULLET_ARCANE_ICE
BULLET_MUSHROOM = BULLET_MYSTERY  # 向后兼容

# ===========================================
# 部落怪物定义
# ===========================================
HORDE_IMAGE_RECT = "horde_image_rect"
ZOMBIE_IMAGE_RECT = HORDE_IMAGE_RECT  # 向后兼容
HORDE_HEAD = "HordeHead"  # 部落头颅 (原ZombieHead)
ZOMBIE_HEAD = HORDE_HEAD  # 向后兼容

# 部落怪物类型
GRUNT = "Grunt"  # 步兵 (原NormalZombie/Goblin)
ORC_WARRIOR = "OrcWarrior"  # 兽人战士 (原ConeheadZombie)
ORC_CHIEFTAIN = "OrcChieftain"  # 兽人大师 (原BucketHeadZombie)
TROLL = "Troll"  # 巨魔 (原FlagZombie)
SKELETON = "Skeleton"  # 骷髅 (原NewspaperZombie)

# 向后兼容别名
ZOMBIE = "Zombie"
NORMAL_ZOMBIE = GRUNT
CONEHEAD_ZOMBIE = ORC_WARRIOR
BUCKETHEAD_ZOMBIE = ORC_CHIEFTAIN
FLAG_ZOMBIE = TROLL
NEWSPAPER_ZOMBIE = SKELETON

BOOMDIE = "BoomDie"

# 怪物属性
LOSTHEAD_HEALTH = 5
NORMAL_HEALTH = 10
FLAG_HEALTH = 15
CONEHEAD_HEALTH = 20
BUCKETHEAD_HEALTH = 30
NEWSPAPER_HEALTH = 15

ATTACK_INTERVAL = 1000
ZOMBIE_WALK_INTERVAL = 70

ZOMBIE_START_X = SCREEN_WIDTH + 50

# 状态
IDLE = "idle"
FLY = "fly"
EXPLODE = "explode"
ATTACK = "attack"
ATTACKED = "attacked"
DIGEST = "digest"
WALK = "walk"
DIE = "die"
CRY = "cry"
FREEZE = "freeze"
SLEEP = "sleep"

# LEVEL STATE
CHOOSE = "choose"
PLAY = "play"

# BACKGROUND
BACKGROUND_DAY = 0
BACKGROUND_NIGHT = 1

# Backward compatibility aliases (for existing code) - Updated to Magic Card names
MANA = ENERGY  # 魔力替代阳光
SUN = MANA  # 向后兼容
SUNFLOWER = MYSTIC_FLOWER  # 向日葵 -> 神秘之花
PEASHOOTER = ARCANE_SHOOTER  # 豌豆射手 -> 奥术射手
SNOWPEASHOOTER = ICE_MAGE  # 寒冰射手 -> 冰霜法师
WALLNUT = STONE_GOLEM  # 坚果墙 -> 石头傀儡
CHERRYBOMB = FIRE_BLAST  # 樱桃炸弹 -> 火焰爆发
THREEPEASHOOTER = ARCANE_TRIPLE  # 三线射手 -> 三重奥术
REPEATERPEA = ARCANE_REPEATER  # 双向豌豆 -> 双重奥术
CHOMPER = "Chomper"  # 吞食者保留原名
PUFFSHROOM = PUFF_MYSTERY  # 小喷菇 -> 谜之雾气
POTATOMINE = MINE_TRAP  # 土豆雷 -> 陷阱地雷
SQUASH = SQUASH_SPIRIT  # 窝瓜 -> 压榨精灵
SPIKEWEED = THORN_BUSH  # 地刺 -> 荆棘丛
JALAPENO = LAVA_BURST  # 火爆辣椒 -> 熔岩爆发
SCAREDYSHROOM = SCAREDY_MYSTIC  # 窝瓜 -> 胆怯者
SUNSHROOM = MYSTIC_SHROOM  # 阳光菇 -> 神秘蘑菇
ICESHROOM = TIME_STOPPER  # 寒冰菇 -> 时间停止者
HYPNOSHROOM = HYPNO_SPHERE  # 催眠蘑菇 -> 催眠球
WALLNUTBOWLING = GOLEM_BOWLING  # 坚果滚球 -> 傀儡滚球
REDWALLNUTBOWLING = CRYSTAL_GUARDIAN  # 红坚果滚球 -> 水晶守卫

CARD_SUNFLOWER = CARD_MYSTIC_FLOWER  # card_sunflower -> card_mysticflower
CARD_PEASHOOTER = CARD_ARCANE_SHOOTER  # card_peashooter -> card_arcaneshooter
CARD_SNOWPEASHOOTER = CARD_ICE_MAGE  # card_snowpea -> card_icemage
CARD_WALLNUT = CARD_STONE_GOLEM  # card_wallnut -> card_stonegolem
CARD_CHERRYBOMB = CARD_FIRE_BLAST  # card_cherrybomb -> card_fireblast
CARD_THREEPEASHOOTER = CARD_ARCANE_TRIPLE  # card_threepeashooter -> card_arcanetriple
CARD_REPEATERPEA = CARD_ARCANE_REPEATER  # card_repeaterpea -> card_arcanerepeater
CARD_CHOMPER = "card_chomper"  # 吞食者保留原名
CARD_PUFFSHROOM = CARD_PUFF_MYSTERY  # card_puffshroom -> card_puffmystery
CARD_POTATOMINE = CARD_MINE_TRAP  # card_potatomine -> card_minetrap
CARD_SQUASH = CARD_SQUASH_SPIRIT  # card_squash -> card_squashspirit
CARD_SPIKEWEED = CARD_THORN_BUSH  # card_spikeweed -> card_thornbush
CARD_JALAPENO = CARD_LAVA_BURST  # card_jalapeno -> card_lavaburst
CARD_SCAREDYSHROOM = CARD_SCAREDY_MYSTIC  # card_scaredyshroom -> card_scaredymystic
CARD_SUNSHROOM = CARD_MYSTIC_SHROOM  # card_sunshroom -> card_mysticshroom
CARD_ICESHROOM = CARD_TIME_STOPPER  # card_iceshroom -> card_timestopper
CARD_HYPNOSHROOM = CARD_HYPNO_SPHERE  # card_hypnoshroom -> card_hypnosphere
CARD_REDWALLNUT = CARD_CRYSTAL_GUARDIAN  # card_redwallnut -> card_crystalguardian

BULLET_PEA = MAGICBOLT_ARCANE  # PeaNormal -> ArcaneNormal
BULLET_PEA_ICE = MAGICBOLT_ARCANE_ICE  # PeaIce -> ArcaneIce

# 向后兼容 - 旧子弹别名已在前面定义

PLANT_HEALTH = 5
STONE_GOLEM_HEALTH = 30
STONE_GOLEM_CRACKED1_HEALTH = 20
STONE_GOLEM_CRACKED2_HEALTH = 10
GOLEM_BOWLING_DAMAGE = 10
PRODUCE_ENERGY_INTERVAL = 7000
FLOWER_ENERGY_INTERVAL = 22000
ENERGY_LIVE_TIME = 7000
ENERGY_VALUE = 25

# 魔力常量（新命名）
MANA_VALUE = ENERGY_VALUE
MANA_LIVE_TIME = ENERGY_LIVE_TIME
PRODUCE_MANA_INTERVAL = PRODUCE_ENERGY_INTERVAL
FLOWER_MANA_INTERVAL = FLOWER_ENERGY_INTERVAL
