# 🗂️ WIKI Index（全局摘要索引）

> 🔄 最后同步：2025-04-06 23:25 | 🤖 维护Agent：v1.0 | 📦 总摘要数：5

## 📊 模块总览

| 摘要ID | 所属模块/类别 | 核心摘要链接 | 关键状态/结论 | 依赖健康度 | 最后更新 |
|---|---|---|---|---|---|
| `abs_20250406210001` | `project/overview` | [🔗](./abstract/project/overview.md) | 项目目标与结构已冻结 | ✅ 无循环依赖 | 04-06 |
| `abs_20250406210002` | `smp/docs` | [🔗](./abstract/smp/smp_readme.md) | SMP库完整文档摘要 | ✅ 无循环依赖 | 04-06 |
| `abs_20250406210003` | `docs/pspnet` | [🔗](./abstract/docs/pspnet_api.md) | PSPNet API参数详解 | ✅ 依赖abs_20250406210002 | 04-06 |
| `abs_20250406215801` | `project/env_setup` | [🔗](./abstract/project/env_setup.md) | 本地环境搭建完成，验证通过 | ✅ 依赖abs_20250406210001 | 04-06 |
| `abs_20250406225001` | `project/training` | [🔗](./abstract/project/training_unet_result.md) | Unet训练完成，IoU=0.7120 | ✅ 依赖abs_20250406215801 | 04-06 |
| `abs_20250406232501` | `project/collaboration` | [🔗](./abstract/project/collaboration_rules.md) | 协作规范：代码由用户执行 | ✅ 依赖abs_20250406210001 | 04-06 |
| `abs_20250406235001` | `project/training` | [🔗](./abstract/project/training_pspnet_result.md) | PSPNet训练完成，IoU=0.6730，对比Unet略低 | ✅ 依赖abs_20250406215801 | 04-06 |

## 🚨 待处理/阻塞项

- [ ] 暂无

## 📝 全局更新日志（近10条）

- `04-06 23:50`: `Experiment` 完成PSPNet训练(50轮)，IoU=0.6730，对比Unet略低，已更新index
- `04-06 23:25`: `Rule` 确立新协作规范：代码由用户执行，Agent仅提供代码/命令，已更新index
- `04-06 22:50`: `Experiment` 完成Unet官方示例训练(100轮)，IoU=0.7120，产出可视化结果，已Ingest
- `04-06 22:00`: `Execute` 完成本地环境搭建与验证，产出 `verify_env.py`，已Ingest
- `04-06 21:25`: `Init` 完成WIKI记忆库初始化，产出3个摘要文件，已更新index
