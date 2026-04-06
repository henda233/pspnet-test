---
abstract_id: abs_20250406225001
source_contents:
  - "main::/run_official_example.py"
  - "log::/wiki/log/training_unet_20250406.md"
dependencies:
  - abs_20250406215801  # env_setup
  - abs_20250406210002  # smp_readme
created_at: 2025-04-06 22:50
updated_at: 2025-04-06 22:50
audit_status: approved
---

# 📖 摘要：Unet官方示例训练实验结果

## 🎯 核心结论与关键信息

- **实验状态**: ✅ 训练成功完成
- **模型**: Unet (ResNet34 encoder) - SMP 官方示例
- **训练配置**: 100 epochs, batch_size=2, input=256×256
- **关键指标**:
  - Final Train Loss: 0.0571
  - Final Val Loss: 0.1118
  - Test Loss: 0.2434
  - IoU Score: 0.6806
- **硬件验证**: RTX 3050 4GB 显存下稳定运行，无OOM

## 📋 实验详情

### 任务类型
CamVid 数据集上的建筑二分类语义分割（Building vs Background）

### 训练参数
| 参数 | 值 | 说明 |
|------|-----|------|
| 模型 | Unet + ResNet34 | SMP 官方示例默认 |
| Epochs | 100 | 用户指定 |
| Batch Size | 2 | 适配4GB显存 |
| Input Size | 256×256 | 适配4GB显存 |
| Loss | DiceLoss | 二分类模式 |
| Optimizer | Adam | lr=2e-4 |
| Scheduler | CosineAnnealingLR | eta_min=1e-5 |

### 训练过程
- 训练时长: ~30分钟
- 损失收敛良好（Train Loss 从 ~0.5 降至 0.0571）
- 验证集与训练集差距适中（Val Loss 0.1118），无明显过拟合

### 推理结果
- 测试集 IoU: 0.6806（合理水平，建筑分割常用基线）
- 生成3张测试样本可视化对比图

## 🔗 依赖与影响链

- **上游依赖**:
  - `abs_20250406215801` - 环境搭建（GPU/CUDA验证）
  - `abs_20250406210002` - SMP库文档（模型API参考）

- **下游被依赖**: 待添加（PSPNet实验等）

- **变更扩散评估**: 中（此实验验证了整套训练流程，可作为后续模型实验模板）

## 🛡️ 审计记录（User Only）

- [x] 等待用户核对
- 📝 修改意见/确认标记: `无。`
