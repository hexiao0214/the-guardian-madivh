## Context

项目已实现基础的spritesheet加载支持（`add-spritesheet-animation-support` change）。当前实现中，加载方式由 `load_all_gfx()` 自动检测目录中是否存在JSON图集文件来决定。

现有需求：需要为每个动画资源显式指定加载方式（独立文件 vs spritesheet），而不是全局自动检测。

## Goals / Non-Goals

**Goals:**
- 提供声明式的动画加载配置
- 支持为每个动画单独指定加载模式
- 默认使用独立文件加载（FRAMES模式）
- 配置与资源定义解耦，便于维护

**Non-Goals:**
- 不实现运行时动态切换加载模式
- 不实现加载模式的热更新
- 不提供GUI配置编辑器

## Decisions

### 1. 配置结构：独立配置文件 vs 内联配置

**决定**: 采用独立配置文件 `animation_load_config.json`，与资源定义JSON分离。

**理由**:
- 关注点分离：资源配置（rect信息）与加载方式配置解耦
- 易于维护：配置变更不影响资源结构
- 单一数据源：避免数据重复和同步问题
- 渐进迁移：无需修改现有 `creature.json`/`enemy.json`

**配置示例**:
```json
{
    "default_mode": "FRAMES",
    "entities": {
        "ArcaneNormal": {
            "mode": "SPRITESHEET",
            "atlas": "creatures_atlas.json",
            "animation": "arcane_idle"
        },
        "Grunt": {
            "mode": "FRAMES"
        }
    }
}
```

### 2. 枚举定义 vs 字符串字面量

**决定**: 使用Python枚举 `AnimationLoadMode` 定义加载模式。

**理由**:
- 类型安全：编译时检查，IDE自动补全
- 可扩展：未来可增加新模式（如 `AUTO`）
- 清晰语义：`FRAMES` vs `SPRITESHEET` 优于 `"FRAMES"` vs `"SPRITESHEET"`

**枚举定义**:
```python
class AnimationLoadMode(Enum):
    FRAMES = "frames"       # 独立文件加载（默认）
    SPRITESHEET = "spritesheet"  # spritesheet加载
```

### 3. 配置加载时机：启动时加载 vs 懒加载

**决定**: 启动时一次性加载配置，运行时直接查表。

**理由**:
- 简单性：无需处理配置加载失败的边缘情况
- 性能：查表O(1)，无需每次加载资源时解析配置
- 一致性：配置在游戏生命周期内保持不变

### 4. 默认行为：FRAMES

**决定**: 当配置中未指定某动画的加载模式时，默认使用 `FRAMES`。

**理由**:
- 向后兼容：现有资源和代码无需任何修改
- 渐进迁移：开发者必须显式指定才能启用spritesheet
- 显式优于隐式：避免意外行为

## Risks / Trade-offs

| 风险 | 影响 | 缓解措施 |
|------|------|----------|
| 配置与资源不同步 | 指定spritesheet但资源不存在 | 加载失败时fallback到FRAMES模式 |
| 配置错误难以调试 | JSON格式错误导致静默失败 | 启动时校验配置JSON schema |
| spritesheet图集引用错误 | 找不到指定的atlas文件 | 记录详细日志，包含文件路径 |

## Migration Plan

1. **Phase 1**: 实现配置加载器和枚举定义
2. **Phase 2**: 修改 `loadCreatureImageRect()`/`loadEnemyImageRect()` 返回配置
3. **Phase 3**: 修改 `load_all_gfx()` 根据配置选择加载方式
4. **Phase 4**: 添加配置校验和警告日志
5. **回滚**: 删除 `animation_load_config.json` 即可恢复默认行为

## Open Questions

1. **多图集共享**：是否允许多个动画共享同一个spritesheet atlas？（已决定支持）
2. **配置覆盖**：是否支持命令行参数覆盖配置文件？（暂不支持，后续按需添加）
3. **动态加载**：是否支持运行时切换加载模式？（不支持，保持简单）
