# 🧠 项目记忆库

> 📅 最后更新：2025-04-06 22:08

---

## 🔔 重要提醒（Must Read）

**⚠️ 本项目已启用 WIKI 记忆库系统！**

WIKI 目录位于：`/home/yuanlin/桌面/AI/综合智能体研究/AI任务范式研究/pspnet-test/wiki/`

**下一次交互时，你必须：**
1. **首先读取 `wiki/index.md`** - 获取全局摘要索引
2. **根据任务需要，读取相关摘要文件**（位于 `wiki/abstract/`）
3. **如有必要，读取日志文件**（位于 `wiki/log/`）

**不要假设你了解项目状态，务必从 WIKI 记忆库获取最新信息！**

---

## 📊 当前项目状态

### 🎯 项目概览
- **项目名称**: pspnet-test
- **目标**: 在本地 RTX 3050 上运行 semantic segmentation（语义分割）训练
- **使用库**: segmentation-models-pytorch (SMP) + PyTorch
- **模型**: PSPNet（金字塔场景解析网络）

### ✅ 已完成里程碑

| 阶段 | 状态 | 完成时间 | 关键产出 |
|------|------|----------|----------|
| WIKI 记忆库初始化 | ✅ | 2025-04-06 21:25 | 3个摘要文件 + index |
| 环境搭建与验证 | ✅ | 2025-04-06 22:00 | `verify_env.py` 验证通过 |

### 🖥️ 环境配置详情

**系统信息：**
- OS: Arch Linux
- GPU: NVIDIA GeForce RTX 3050 Laptop GPU
- 显存: 4GB（限制条件！）
- CUDA: 13.2 (Driver) / 13.0 (Runtime)

**Python 环境：**
- Python: 3.12.12（通过 uv 创建虚拟环境）
- PyTorch: 2.11.0+cu130
- Torchvision: 0.26.0+cu130
- SMP: 0.5.0
- OpenCV: 4.13.0
- Matplotlib: 3.10.8
- NumPy: 2.4.4

**验证结果：** ✅ 所有依赖正确安装，GPU 推理测试通过

### 📁 项目结构

```
pspnet-test/
├── verify_env.py           # 环境验证脚本 ✅已验证通过
├── binary_segmentation_buildings.py  # 官方示例（未运行）
├── requirements.txt        # 依赖列表
├── .venv/                  # uv 虚拟环境
└── wiki/                   # WIKI 记忆库系统 ⭐
    ├── index.md            # 全局摘要索引（必须首先读取！）
    ├── abstract/           # 摘要文件目录
    │   ├── project/
    │   │   ├── overview.md      # 项目概述
    │   │   └── env_setup.md     # 环境搭建摘要 ✅最新
    │   ├── smp/
    │   │   └── smp_readme.md    # SMP库文档摘要
    │   └── docs/
    │       └── pspnet_api.md    # PSPNet API摘要
    └── log/                # 操作日志目录
        ├── init_20250406.md
        └── env_setup_20250406.md  # 环境搭建日志 ✅最新
```

---

## 📋 待办事项

### 🔜 下一步候选任务

用户已确认"继续"，可能的下一步：

1. **运行官方示例** `binary_segmentation_buildings.py`
   - 需调整参数适应 4GB 显存（batch_size=2, 256x256）
   - 使用 CamVid 数据集（自动下载，~100MB）

2. **编写专门的 PSPNet 训练脚本**
   - 将示例中的 Unet 改为 PSPNet
   - 保持其他逻辑不变

3. **先运行简单推理测试**
   - 无需数据集，仅验证 PSPNet 前向传播
   - 快速验证环境

---

## 🔗 关键文件路径

| 文件 | 路径 | 说明 |
|------|------|------|
| WIKI 索引 | `wiki/index.md` | **每次必须首先读取** |
| 环境验证脚本 | `verify_env.py` | 已验证通过 |
| 官方示例 | `binary_segmentation_buildings.py` | 待运行/修改 |
| 环境摘要 | `wiki/abstract/project/env_setup.md` | 详细环境信息 |

---

## ⚠️ 硬件约束提醒

**RTX 3050 4GB 显存限制：**
- 原始示例参数：`batch_size=8`, `input_size=(320,320)`
- **建议调整为**：`batch_size=2`, `input_size=(256,256)`
- 训练前必须修改参数，否则会出现 OOM（显存不足）

---

## 📝 历史记录

- `2025-04-06 21:25` - 完成 WIKI 记忆库初始化
- `2025-04-06 22:00` - 完成环境搭建与验证，所有依赖安装正确

---

*此记忆库需配合 WIKI 记忆库使用。执行任何任务前，请先读取 wiki/index.md！*
