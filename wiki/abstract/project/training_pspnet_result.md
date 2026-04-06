---
abstract_id: abs_20250406234901
source_contents:
  - "main::/train_pspnet.py"
dependencies:
  - "abs_20250406210001"
  - "abs_20250406234501"
created_at: 2025-04-06 23:49:00
updated_at: 2025-04-06 23:50:00
audit_status: pending
---

# 📖 摘要：PSPNet训练结果

## 🎯 核心结论与关键信息

- **任务完成**：PSPNet训练脚本成功运行，50 epochs完成
- **性能对比**：在当前配置下，Unet IoU (0.712) > PSPNet IoU (0.673)
- **结论**：对于简单的二分类分割任务，Unet可能是更好的选择；PSPNet模型体积更小（~14M vs ~24M），在多类别复杂场景下表现更好
- **关键问题**：PSPNet存在过拟合（训练损失0.04 vs 验证损失0.12）

## 📋 内容概述

基于需求2的CamVid建筑二分类数据集，使用PSPNet模型进行50 epochs训练，与Unet进行性能对比。

### 训练配置对比

| 参数 | PSPNet (本实验) | Unet (需求2) |
|------|-----------------|--------------|
| 模型 | PSPNet | Unet |
| Encoder | resnet34 | resnet34 |
| Epochs | 50 | 100 |
| Batch Size | 4 | 2 |
| Input Size | 256×256 | 256×256 |
| Learning Rate | 2e-4 (Adam) | 2e-4 (Adam) |
| 总参数量 | ~14M | ~24M |

### 最终指标

| 指标 | PSPNet | Unet (需求2) | 对比 |
|------|--------|--------------|------|
| **Final Training Loss** | 0.0426 | 0.0220 | ⚠️ Unet更低 |
| **Final Validation Loss** | 0.1227 | 0.1080 | ⚠️ Unet更低 |
| **Test Loss** | 0.2460 | 0.1870 | ❌ Unet更低 |
| **IoU Score** | **0.6730** | **0.7120** | ❌ Unet高 3.9% |

### 输出文件

```
binary_segmentation_data/
├── pspnet_output/
│   ├── pspnet_train_val_losses.png    # 训练曲线
│   ├── pspnet_test_result_*.png       # 测试结果可视化
│   ├── pspnet_train_sample.png        # 样本可视化
│   ├── pspnet_validation_sample.png
│   └── pspnet_test_sample.png
└── pspnet_checkpoints/
    ├── best_model.pth                  # 最佳模型
    └── final_model.pth                 # 最终模型
```

## 🔗 依赖与影响链

- **上游依赖**：
  - `abs_20250406210001` (project/overview) - 项目整体背景
  - `abs_20250406234501` (project/training_pspnet_plan) - 训练计划

- **下游被依赖**：暂无

- **变更扩散评估**：低（此为实验结果记录，变更不影响其他文档）

## 🛡️ 审计记录（User Only）

- [ ] 用户已核对关键信息
- 📝 修改意见/确认标记：
