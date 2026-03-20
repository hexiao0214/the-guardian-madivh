__author__ = "guardian_team"

import os
import sys
import json
import logging
from abc import abstractmethod
import pygame as pg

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
                                frames = load_image_frames(
                                    dir3, image_name, colorkey, accept
                                )
                                if frames:
                                    graphics[image_name] = frames
                                    loaded_count += 1
                                else:
                                    failed_count += 1
                            else:
                                image_name, _ = os.path.splitext(name2)
                                frames = load_image_frames(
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
    file_path = os.path.join("source", "data", "entity", "creature.json")
    f = open(file_path)
    data = json.load(f)
    f.close()
    return data[c.ALLIANCE_IMAGE_RECT]


def loadEnemyImageRect():
    file_path = os.path.join("source", "data", "entity", "enemy.json")
    f = open(file_path)
    data = json.load(f)
    f.close()
    return data[c.HORDE_IMAGE_RECT]


pg.init()
pg.display.set_caption(c.ORIGINAL_CAPTION)
SCREEN = pg.display.set_mode(c.SCREEN_SIZE)

GFX = load_all_gfx(os.path.join("resources", "graphics"))
CREATURE_RECT = loadCreatureImageRect()
ENEMY_RECT = loadEnemyImageRect()

# 向后兼容别名
PLANT_RECT = CREATURE_RECT  # 原名
ALLIANCE_RECT = CREATURE_RECT  # 新名
ZOMBIE_RECT = ENEMY_RECT  # 原名
HORDE_RECT = ENEMY_RECT  # 新名
