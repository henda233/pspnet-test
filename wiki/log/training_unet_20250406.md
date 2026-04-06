---
log_id: log_20250406225001
timestamp: 2025-04-06 22:50
user: pico:pico-user
session: pico:bd64eaf8-2ba9-4d28-81d9-e10b847b3abb
type: experiment
related_abstract: abs_20250406225001
---

# 🧪 实验日志：Unet官方示例训练

## 🎯 任务目标
运行 SMP 官方示例 binary_segmentation_buildings.py，完成模型训练与推理验证。

## 📝 执行记录

### 阶段1：脚本准备
- **时间**: 2025-04-06 22:56
- **操作**: 基于官方示例修改参数，适配 RTX 3050 4GB 显存
- **修改内容**:
  - epochs: 200 → 100
  - batch_size: 8 → 2
  - input_image_reshape: (320,320) → (256,256)
- **产出文件**: `run_official_example.py`

### 阶段2：数据准备
- **数据集**: CamVid（自动下载）
- **下载方式**: `git clone https://github.com/alexgkendall/SegNet-Tutorial`
- **数据规模**:
  - 训练集: 367张图像
  - 验证集: 101张图像
  - 测试集: 233张图像

### 阶段3：模型训练（100轮）
- **开始时间**: 2025-04-06 22:20（估算）
- **完成时间**: 2025-04-06 22:50:19
- **训练时长**: ~30分钟
- **训练配置**:
  - 模型: Unet + ResNet34 encoder
  - 损失函数: DiceLoss
  - 优化器: Adam (lr=2e-4)
  - 调度器: CosineAnnealingLR
- **训练结果**:
  - Epoch 100/100, Training Loss: 0.0571, Validation Loss: 0.1118
  - 损失曲线保存: `train_val_losses.png`

### 阶段4：测试推理
- **时间**: 2025-04-06 22:50:19
- **结果**:
  - Test Loss: 0.2434
  - IoU Score: 0.6806
- **可视化输出**:
  - train_sample.png
  - validation_sample.png
  - test_sample.png
  - test_result_0.png / test_result_1.png / test_result_2.png
  - train_val_losses.png

## ✅ 实验结论

1. **训练成功**: 100轮训练正常完成，无OOM错误
2. **性能达标**: IoU=0.6806，对于建筑二分类分割是合理的结果
3. **显存适配**: batch_size=2, 256x256输入在4GB显存下运行稳定
4. **验证环境**: 完整验证了 SMP 库 + PyTorch CUDA 环境可用性

## 📁 产出文件

```
binary_segmentation_data/
├── dataset/CamVid/              # 数据集
└── output_images/               # 输出结果
    ├── train_sample.png
    ├── validation_sample.png
    ├── test_sample.png
    ├── train_val_losses.png     # 损失曲线
    └── test_result_*.png        # 推理结果(3张)

run_official_example.py          # 本次训练脚本
```

## 🚀 下一步建议

1. 保持 Unet 成功基础上，可尝试改为 PSPNet 模型
2. 调整超参数（lr, 数据增强）提升 IoU
3. 增加 epochs 观察过拟合情况
