"""
TestHelper - 游戏测试辅助工具

提供模拟鼠标点击的能力，用于自动化测试游戏功能。

Usage:
    from source.testing import TestHelper

    # 创建测试助手
    test = TestHelper(level)

    # 基本点击
    test.click_position(100, 200)  # 点击坐标(100, 200)
    test.click_card(0)               # 点击第一个卡片

    # 高级操作
    test.place_plant(2, 3, 'Mage')  # 在网格(2,3)放置Mage
    test.collect_sun()                # 收集所有阳光
"""

__author__ = "guardian_team"
__version__ = "1.0.0"

import logging
from source import constants as c

logger = logging.getLogger(__name__)


class TestHelper:
    """游戏测试辅助工具 - 提供模拟鼠标点击能力"""

    # 卡片位置常量
    CARD_X_START = 87  # 第一张卡片的x坐标
    CARD_Y = 8  # 卡片的y坐标
    CARD_SPACING = 55  # 卡片间距

    def __init__(self, level):
        """
        初始化测试助手

        Args:
            level: Level实例，游戏的主要状态对象
        """
        self.level = level

    def click_position(self, x: int, y: int, button: int = 0) -> bool:
        """
        模拟在指定坐标点击鼠标

        Args:
            x: 屏幕x坐标
            y: 屏幕y坐标
            button: 鼠标按钮 (0=左键, 1=右键)

        Returns:
            bool: 点击是否成功
        """
        pos = (x, y)

        # 检查是否正在拖拽植物
        if self.level.drag_plant:
            if button == 0:
                # 左键放置植物
                self.level.addPlant()
                return True
            elif button == 1:
                # 右键取消拖拽
                self.level.removeMouseImage()
                return True
        else:
            # 检查菜单栏点击
            try:
                result = self.level.menubar.checkCardClick(pos)
                if result:
                    plant_name, card = result
                    self.level.setupMouseImage(plant_name, card)
                    logger.debug(f"点击卡片成功: {plant_name}")
                    return True
            except Exception as e:
                logger.error(f"点击卡片失败: {e}")

        return False

    def click_card(self, index: int, button: int = 0) -> bool:
        """
        通过索引点击卡片

        Args:
            index: 卡片在菜单栏中的索引 (0-based)
            button: 鼠标按钮 (0=左键, 1=右键)

        Returns:
            bool: 是否成功点击卡片
        """
        # 计算卡片位置
        x = self.CARD_X_START + index * self.CARD_SPACING
        y = self.CARD_Y

        # 获取卡片位置
        card_rect = self.level.menubar.card_list[index].rect
        center_x = card_rect.centerx
        center_y = card_rect.centery

        logger.debug(f"点击卡片 {index}: 位置 ({center_x}, {center_y})")

        return self.click_position(center_x, center_y, button)

    def place_plant(self, grid_x: int, grid_y: int, plant_name: str = None) -> bool:
        """
        在指定网格位置放置植物

        这个方法会先找到匹配的卡片，点击选择后放置植物。

        Args:
            grid_x: 网格x坐标 (0-8)
            grid_y: 网格y坐标 (0-4)
            plant_name: 植物名称，如果为None则使用已选中的卡片

        Returns:
            bool: 是否成功放置植物
        """
        # 如果没有指定植物名称，检查是否已有选中
        if plant_name is None:
            if not self.level.drag_plant:
                logger.warning("没有选中任何卡片")
                return False
            return self._click_grid_position(grid_x, grid_y)

        # 找到匹配的卡片
        card_index = self._find_card_index(plant_name)
        if card_index is None:
            logger.warning(f"找不到植物卡片: {plant_name}")
            return False

        # 点击卡片选择
        if not self.click_card(card_index):
            logger.warning(f"选择卡片失败: {plant_name}")
            return False

        # 点击网格位置放置
        return self._click_grid_position(grid_x, grid_y)

    def collect_sun(self) -> int:
        """
        收集所有可见的阳光

        Returns:
            int: 收集的阳光数量
        """
        collected = 0
        suns_to_collect = list(self.level.mana_group)

        for sun in suns_to_collect:
            try:
                # 检查阳光是否还在组中
                if sun in self.level.mana_group:
                    if sun.checkCollision(sun.rect.centerx, sun.rect.centery):
                        collected += 1
            except Exception as e:
                logger.warning(f"收集阳光时出错: {e}")

        logger.debug(f"收集了 {collected} 个阳光")
        return collected

    def _find_card_index(self, plant_name: str) -> int:
        """
        根据植物名称查找卡片索引

        Args:
            plant_name: 植物名称

        Returns:
            int: 卡片索引，如果找不到返回None
        """
        from source.component.menubar import plant_name_list

        try:
            return plant_name_list.index(plant_name)
        except ValueError:
            return None

    def _click_grid_position(self, grid_x: int, grid_y: int) -> bool:
        """
        点击网格对应的屏幕位置

        Args:
            grid_x: 网格x坐标
            grid_y: 网格y坐标

        Returns:
            bool: 是否成功
        """
        try:
            # 获取网格对应的屏幕位置
            x, y = self.level.map.getMapGridPos(grid_x, grid_y)
            logger.debug(f"网格 ({grid_x}, {grid_y}) -> 屏幕 ({x}, {y})")

            # 点击该位置
            return self.click_position(x, y)
        except Exception as e:
            logger.error(f"点击网格位置失败: {e}")
            return False

    def wait_and_click(self, x: int, y: int, wait_ms: int = 100) -> bool:
        """
        等待一段时间后点击 (用于需要等待动画完成的情况)

        Args:
            x: 屏幕x坐标
            y: 屏幕y坐标
            wait_ms: 等待毫秒数

        Returns:
            bool: 点击是否成功
        """
        import time

        time.sleep(wait_ms / 1000.0)
        return self.click_position(x, y)


# 示例用法
if __name__ == "__main__":
    print(__doc__)
