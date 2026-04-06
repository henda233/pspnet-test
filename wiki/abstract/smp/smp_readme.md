---
abstract_id: abs_20250406210002
source_contents:
  - "smp::/README.md"
dependencies: []
created_at: 2025-04-06 21:25:00
updated_at: 2025-04-06 21:25:00
audit_status: pending
---

# 📖 摘要：Segmentation Models PyTorch (SMP) 库文档

## 🎯 核心结论与关键信息

- **库定位**：基于PyTorch的图像语义分割神经网络库，提供高级API
- **核心特性**：
  - 12种编码器-解码器架构（Unet, Unet++, Segformer, DPT, PSPNet等）
  - 800+预训练卷积和Transformer编码器（含timm支持）
  - 常用训练指标和损失函数（Dice, Jaccard, Tversky等）
  - 支持ONNX导出和torch脚本/编译
- **环境要求**：Python 3.9+, PyTorch 1.9+
- **安装**：`pip install segmentation-models-pytorch`

## 📋 内容概述

SMP库提供极简的高级API，仅需两行代码即可创建神经网络。核心使用流程：

```python
import segmentation_models_pytorch as smp
model = smp.PSPNet(
    encoder_name="resnet34",
    encoder_weights="imagenet",
    in_channels=3,
    classes=1,
)
```

**支持模型架构**：Unet, Unet++, MAnet, Linknet, FPN, PSPNet, PAN, DeepLabV3, DeepLabV3+, UPerNet, Segformer, DPT

**关键API功能**：
- `in_channels`：支持任意输入通道数（含预训练权重适配）
- `aux_params`：辅助分类输出配置
- `encoder_depth`：可调节编码器深度以控制模型复杂度

## 🔗 依赖与影响链

- **上游依赖**：PyTorch 1.9+, Python 3.9+, timm（可选）

- **下游被依赖**：
  - `docs::/segmentation_models.pytorch关于pspnet的文档.md`（PSPNet API详解）
  - `smp::/examples/*`（示例代码基于SMP库API）
  - 本项目所有训练计划

- **变更扩散评估**：高（SMP库版本更新会影响所有模型使用方式）

## 🛡️ 审计记录（User Only）

- [x] 用户已核对关键信息
- 📝 修改意见/确认标记：`无问题。`
