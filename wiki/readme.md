---
project_mapping:
  main: /home/yuanlin/桌面/AI/综合智能体研究/AI任务范式研究/pspnet-test
  smp: /home/yuanlin/桌面/AI/综合智能体研究/AI任务范式研究/pspnet-test/segmentation_models.pytorch
  docs: /home/yuanlin/桌面/AI/综合智能体研究/AI任务范式研究/pspnet-test/docs
  skills: /home/yuanlin/桌面/AI/综合智能体研究/AI任务范式研究/pspnet-test/skills
---

# 🗂️ WIKI 记忆库：PSPNet语义分割模型训练测试

> 🎯 **项目目标**：基于开源项目 `segmentation_models.pytorch`，实现PSPNet模型在远程服务器GPU上的训练测试。

## 📚 WIKI 结构

```
wiki/
├── readme.md          # 本文件：WIKI概述与项目映射
├── index.md           # 全局摘要索引
├── abstract/          # 内容摘要
│   ├── project/       # 项目文档摘要
│   ├── smp/           # SMP库文档摘要
│   └── examples/      # 示例代码摘要
├── request/           # 用户需求
├── plan/              # 执行计划
├── log/               # 更新日志（含git_commit_hash锚点）
└── conflict/          # 冲突审计
```

## 🔗 核心内容路径映射

| 内容类别 | 路径 | 说明 |
|---------|------|------|
| 项目README | `main::/README.md` | 项目目标与文档索引 |
| SMP官方文档 | `smp::/README.md` | segmentation_models.pytorch完整文档 |
| PSPNet文档 | `docs::/segmentation_models.pytorch关于pspnet的文档.md` | PSPNet API详细说明 |
| 示例代码 | `smp::/examples/` | 训练/推理/部署示例 |

## 📝 变更记录

| 日期 | 操作 | 内容 |
|------|------|------|
| 2025-04-06 | 初始化 | 建立WIKI记忆库结构，完成初始摘要 |
