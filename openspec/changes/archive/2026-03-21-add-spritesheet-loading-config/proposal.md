## Why

在实现spritesheet加载支持后，需要提供灵活的配置机制，允许开发者为每个动画资源选择合适的加载方式（独立文件 vs spritesheet），而不是一刀切的全局策略。这样可以：

1. **渐进迁移**：逐步将常用动画迁移到spritesheet，不影响现有代码
2. **按需优化**：高频动画用spritesheet减少I/O，低频动画保持独立文件便于调试
3. **向后兼容**：默认使用独立文件加载，确保现有资源和代码无需修改

## What Changes

- **新增** `AnimationLoadMode` 枚举：定义 `FRAMES`（独立文件）和 `SPRITESHEET`（卷轴图片）两种模式
- **新增** `AnimationLoadConfig` 配置类：存储每个动画的加载模式和spritesheet配置
- **新增** `AnimationLoadConfigLoader`：从JSON加载动画配置
- **扩展** `loadCreatureImageRect()` 和 `loadEnemyImageRect()`：返回包含加载配置的完整数据
- **扩展** `load_all_gfx()`：根据配置选择加载方式

## Capabilities

### New Capabilities

- `animation-load-config`: 动画加载模式配置能力，支持为每个动画指定加载方式
- `spritesheet-atlas-reference`: spritesheet图集引用配置能力，支持在配置中引用共享图集

### Modified Capabilities

- `spritesheet-loading`: 修改为先使用配置中的加载模式，不再自动检测

## Impact

- **新增文件**：`source/data/entity/animation_load_config.json` 存放全局配置
- **修改文件**：`source/tool.py` 增加配置加载和条件分支逻辑
- **配置格式**：`creature.json` 和 `enemy.json` 增加可选的 `load_mode` 字段
- **向后兼容**：默认行为不变，现有代码无需修改
