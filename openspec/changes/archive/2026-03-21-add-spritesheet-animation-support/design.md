## Context

当前游戏使用Pygame框架，动画帧加载位于 `source/tool.py`：
- `load_image_frames()`: 从目录加载预切好的独立图片（格式：`name_0.png`, `name_1.png`...）
- `get_image()`: 支持从大图切割子图（接收x, y, width, height参数）
- JSON配置 (`creature.json`, `enemy.json`): 定义帧裁剪区域（x, width）

现有帧数据结构为 `List[pg.Surface]`，每个动画（如walk_frames, attack_frames）是一个Surface列表。

## Goals / Non-Goals

**Goals:**
- 支持从spritesheet单张图片加载帧序列
- 兼容TexturePacker JSON Hash格式
- 与现有帧数组系统无缝集成
- 零破坏性变更，向后兼容

**Non-Goals:**
- 不实现运行时动画编辑
- 不支持旋转帧（rotated flag）
- 不实现图集打包功能（仅解析现有图集）

## Decisions

### 1. JSON图集格式选择：TexturePacker JSON Hash

**决定**: 采用TexturePacker导出的JSON Hash格式作为主要支持格式。

**理由**:
- JSON Hash格式包含 `frames` 对象，键为帧名，易于调试
- `animations` 字段直接定义动画序列，减少手动配置
- `meta` 包含图片元信息
- 现有项目已有类似JSON结构（creature.json的x/width定义）

**替代方案考虑**:
- JSON Array格式：更适合自动化生成，但可读性差
- Shoebox格式：简单但功能有限
- 自定义格式：灵活性高但需要维护转换工具

### 2. 复用 `get_image()` 而非新建切割函数

**决定**: 继续使用现有 `get_image(sheet, x, y, w, h)` 进行帧切割。

**理由**:
- 已有完善的colorkey和scale支持
- 代码复用，减少维护成本
- 行为一致，现有组件无需修改

### 3. 加载入口：扩展 `load_all_gfx()` 自动检测

**决定**: 在 `load_all_gfx()` 中增加对spritesheet目录的检测。

**理由**:
- 自动发现，无需修改调用方
- 检测目录中是否存在 `.json` 图集文件
- 保持现有加载流程一致性

**JSON配置扩展方案**:
```json
{
    "alliance_image_rect": { ... },
    "alliance_image_rect_spritesheet": "ArcaneNormal",
    "spritesheet_atlas": {
        "ArcaneNormal": {
            "image": "creatures.png",
            "frame_width": 64,
            "frame_height": 64,
            "animations": {
                "idle": [0, 1, 2, 3],
                "attack": [4, 5, 6, 7]
            }
        }
    }
}
```

### 4. 返回值兼容：返回帧数组

**决定**: spritesheet加载返回与现有格式完全一致的 `List[pg.Surface]`。

**理由**:
- `Horde.loadFrames()` 和 `Alliance.loadFrames()` 直接使用
- 无需修改调用方代码
- 内部实现对调用方透明

## Risks / Trade-offs

| 风险 | 影响 | 缓解措施 |
|------|------|----------|
| spritesheet图片过大 | 内存占用增加 | 限制单图集尺寸（建议<2048x2048） |
| 帧率不统一 | 动画节奏不一致 | 配置中指定每帧持续时间 |
| 图集格式差异 | 部分资源不兼容 | 渐进支持，优先TexturePacker |
| 裁剪区域错误 | 帧图片错位 | 严格校验JSON schema |

## Open Questions

1. **动画帧率**：是否需要在JSON中定义fps，还是统一使用现有定时逻辑？
2. **图集缓存**：是否需要缓存已解析的Surface以避免重复切割？
3. **打包工具集成**：是否需要提供转换脚本将旧图片目录转为spritesheet？

建议：
- 帧率保持现有逻辑，JSON中fps为可选字段
- 实现简单缓存（dict），key为 (image_path, rect)
- 后续迭代再添加转换脚本
