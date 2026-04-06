---
abstract_id: abs_20250406210003
source_contents:
  - "docs::/segmentation_models.pytorch关于pspnet的文档.md"
dependencies:
  - "abs_20250406210002"
created_at: 2025-04-06 21:25:00
updated_at: 2025-04-06 21:25:00
audit_status: pending
---

# 📖 摘要：PSPNet API 详细说明

## 🎯 核心结论与关键信息

- **模型定位**：全卷积神经网络，专为高分辨率图像语义分割设计
- **架构特点**：由编码器 + 空间金字塔（解码器）组成，不使用"精细特征"
- **适用场景**：多类别高分辨率图像分割
- **局限性**：不适合检测小物体和生成精确的像素级掩码

## 📋 内容概述

PSPNet完整API签名及参数说明：

```python
class PSPNet(
    encoder_name='resnet34',
    encoder_weights='imagenet',
    encoder_depth=3,
    psp_out_channels=512,
    decoder_use_norm='batchnorm',
    psp_dropout=0.2,
    in_channels=3,
    classes=1,
    activation=None,
    upsampling=8,
    aux_params=None,
    **kwargs
)
```

**关键参数**：

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `encoder_name` | str | 'resnet34' | 编码器/骨干网络名称 |
| `encoder_depth` | int | 3 | 编码器阶段数 [3,5]，每阶段特征空间尺寸减半 |
| `encoder_weights` | str/None | 'imagenet' | 预训练权重：None/random, 'imagenet', 或其他 |
| `psp_out_channels` | int | 512 | 空间金字塔滤波器数量 |
| `decoder_use_norm` | bool/str/dict | 'batchnorm' | 归一化层配置 |
| `psp_dropout` | float | 0.2 | 空间dropout率 [0,1) |
| `in_channels` | int | 3 | 输入通道数（RGB=3，灰度=1） |
| `classes` | int | 1 | 输出掩码类别数/通道数 |
| `activation` | str/callable/None | None | 最终激活函数：'sigmoid'/'softmax'/'tanh'等 |
| `upsampling` | int | 8 | 最终上采样因子，默认8保持输入输出尺寸一致 |
| `aux_params` | dict/None | None | 辅助分类输出配置（含pooling/dropout/activation/classes） |

**归一化选项**：batchnorm, identity, layernorm, instancorm, inplace

## 🔗 依赖与影响链

- **上游依赖**：
  - `smp::/README.md` - SMP库基础概念和安装
  - SMP库核心模块（encoders/decoders）

- **下游被依赖**：
  - 本项目PSPNet训练实现代码

- **变更扩散评估**：中（API参数变更影响模型实例化代码）

## 🛡️ 审计记录（User Only）

- [x] 用户已核对关键信息
- 📝 修改意见/确认标记：`没有问题。`
