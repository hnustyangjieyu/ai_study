# 训练脚本目录

本目录用于存放训练相关的所有脚本和配置。

## 📂 建议的子目录结构

```
03_训练脚本/
├── train.py               # 主训练脚本
├── config.yaml            # 训练配置文件
├── utils/                 # 训练工具函数
├── checkpoints/           # 模型检查点（.gitignore）
└── README.md              # 本文件
```

## 📋 训练检查清单

- [ ] 训练脚本编写完成
- [ ] 配置文件设置完成
- [ ] 数据加载器测试通过
- [ ] 小规模测试通过
- [ ] 训练监控配置完成

## 🚀 训练命令示例

```bash
# 单GPU训练
python train.py --config config.yaml

# 多GPU训练
torchrun --nproc_per_node=4 train.py --config config.yaml
```

