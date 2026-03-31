## Why

当前游戏动画加载依赖预切好的独立图片文件（每帧一张图），这导致：
1. **文件管理复杂**：一个动画几十张图片，散落在不同目录
2. **I/O性能差**：大量小文件读取增加磁盘开销
3. **工作流不兼容**：美术工具导出的spritesheet需要手动拆分

Spritesheet（卷轴图片）是一种成熟的游戏资源组织方式，将多帧动画整合到单张图片中，配合JSON图集定义帧位置。需要增加对这种格式的原生支持。

## What Changes

- **新增** `load_spritesheet_frames()` 函数：从JSON图集定义中解析spritesheet，切割出帧序列
- **新增** `load_spritesheet_atlas()` 函数：加载TexturePacker/Shoebox格式的JSON图集文件
- **扩展** `load_all_gfx()` 函数：自动检测spritesheet格式并调用相应加载器
- **新增** JSON图集配置支持：复用现有的 `creature.json` / `enemy.json` 结构扩展帧定义

## Capabilities

### New Capabilities

- `spritesheet-loading`: spritesheet图片加载和帧解析能力，支持TexturePacker JSON Hash格式
- `spritesheet-integration`: 与现有帧数组动画系统的无缝集成

### Modified Capabilities

- 无（保持向后兼容，现有加载方式不受影响）

## Impact

- **新增文件**：`source/tool.py` 增加spritesheet相关函数
- **配置扩展**：`source/data/entity/creature.json` 和 `enemy.json` 增加spritesheet定义
- **依赖变化**：无新外部依赖，纯Python实现
- **向后兼容**：现有代码无需修改，spritesheet为可选功能
