# 金融投资建议生成式AI模型训练项目

这是一个完整的、可运行的金融投资建议生成模型训练项目，基于GPT-2架构，适配Mac环境。

## 🎯 项目特点

- ✅ **开箱即用**: 完整的代码和配置，可以直接运行
- ✅ **Mac优化**: 自动检测并使用Apple Silicon GPU (MPS)
- ✅ **完整流程**: 数据准备 → 模型训练 → 评估测试 → 推理应用
- ✅ **中文支持**: 针对中文金融投资场景优化

## 📁 项目结构

```
生成式AI模型训练/
├── 01_数据准备/
│   ├── prepare_data.py      # 数据准备脚本
│   └── processed_data/      # 处理后的数据（自动生成）
├── 02_模型架构/
│   └── model.py             # 模型定义
├── 03_训练脚本/
│   ├── train.py             # 训练主脚本
│   └── checkpoints/         # 模型检查点（训练后生成）
├── 04_评估测试/
│   ├── inference.py         # 推理脚本（交互式问答）
│   ├── evaluate.py          # 评估脚本
│   └── results/             # 评估结果
├── 05_部署应用/             # 部署相关（待扩展）
├── 06_文档资料/             # 文档资料
├── config.yaml              # 配置文件
├── requirements.txt         # Python依赖
├── run.sh                   # 一键运行脚本
├── 训练计划.md              # 详细训练计划
└── README.md                # 本文件
```

## 🚀 快速开始

### 1. 安装依赖

```bash
cd 生成式AI模型训练
pip install -r requirements.txt
```

### 2. 准备数据

```bash
python3 01_数据准备/prepare_data.py
```

这会生成训练所需的JSONL格式数据文件。

### 3. 开始训练

```bash
python3 03_训练脚本/train.py
```

或者使用一键运行脚本：

```bash
./run.sh
```

### 4. 测试推理

训练完成后，运行推理脚本：

```bash
python3 04_评估测试/inference.py
```

## 📋 使用步骤详解

### 步骤1: 环境准备

确保你的Mac上已安装：
- Python 3.8+
- pip

安装依赖：
```bash
pip install -r requirements.txt
```

### 步骤2: 数据准备

项目已包含示例金融投资建议数据，运行数据准备脚本：

```bash
python3 01_数据准备/prepare_data.py
```

这会生成：
- `01_数据准备/processed_data/train.jsonl` - 训练集
- `01_数据准备/processed_data/val.jsonl` - 验证集
- `01_数据准备/processed_data/test.jsonl` - 测试集

**提示**: 你可以修改 `prepare_data.py` 中的 `SAMPLE_DATA` 来添加更多训练数据。

### 步骤3: 配置调整（可选）

编辑 `config.yaml` 来调整训练参数：

```yaml
training:
  batch_size: 4          # Mac上建议较小batch size
  learning_rate: 5e-5    # 学习率
  num_epochs: 10         # 训练轮数
```

### 步骤4: 模型训练

```bash
python3 03_训练脚本/train.py
```

训练过程会显示：
- 训练进度
- 损失值
- 验证集性能

训练完成后，模型会保存在 `03_训练脚本/checkpoints/financial_advisor_model/`

### 步骤5: 模型评估

```bash
python3 04_评估测试/evaluate.py
```

这会评估模型在测试集上的表现。

### 步骤6: 交互式问答

```bash
python3 04_评估测试/inference.py
```

进入交互模式，输入你的投资问题，模型会生成建议。

## ⚙️ 配置说明

### 设备配置

项目会自动检测并使用最佳设备：
- **Apple Silicon Mac**: 使用MPS (Metal Performance Shaders)
- **NVIDIA GPU**: 使用CUDA
- **其他**: 使用CPU

可以在 `config.yaml` 中手动指定：
```yaml
device: "mps"  # 或 "cpu", "cuda"
```

### 模型配置

默认使用GPT-2小型模型（124M参数），适合Mac环境。如需使用更大模型，修改 `config.yaml`:

```yaml
model:
  model_name: "gpt2-medium"  # 或 "gpt2-large"
```

### 训练配置

Mac环境建议配置：
- `batch_size: 4` - 较小的batch size
- `gradient_accumulation_steps: 4` - 梯度累积模拟更大batch
- `num_epochs: 10` - 根据数据量调整

## 📊 示例问答

训练后，模型可以回答类似这样的问题：

**问题**: "我是一个30岁的上班族，月收入1万元，有10万元存款，想开始投资理财，应该怎么做？"

**回答**: "根据您的情况，建议采用稳健型投资策略：1. 保留3-6个月生活费作为紧急备用金（约3-6万元）2. 剩余资金可以这样分配：50%投资于货币基金或银行理财产品（低风险），30%投资于指数基金（中风险），20%可以尝试股票基金（中高风险）..."

## 🔧 常见问题

### Q: 训练很慢怎么办？
A: 
- 减少 `num_epochs`
- 减少 `max_samples` 限制数据量
- 使用更小的模型（如gpt2）

### Q: 内存不足怎么办？
A:
- 减小 `batch_size`
- 减小 `max_length`
- 使用CPU训练（虽然更慢）

### Q: 如何添加更多训练数据？
A: 编辑 `01_数据准备/prepare_data.py`，在 `SAMPLE_DATA` 列表中添加更多问答对。

### Q: 模型生成的内容不够好？
A:
- 增加训练数据量
- 增加训练轮数
- 调整学习率
- 使用更大的模型

## 📈 性能优化建议

1. **数据增强**: 添加更多高质量的金融投资问答数据
2. **模型微调**: 使用更大的预训练模型
3. **训练策略**: 尝试不同的学习率调度策略
4. **后处理**: 对生成结果进行过滤和优化

## 🛠️ 扩展功能

### 添加更多数据源
- 爬取金融论坛问答
- 使用公开的金融数据集
- 人工标注高质量数据

### 改进模型
- 使用GPT-2 Medium/Large
- 尝试其他架构（如ChatGLM、Baichuan等中文模型）
- 添加检索增强生成（RAG）

### 部署应用
- 开发Web API（FastAPI）
- 创建Web界面
- 部署到云服务

## 📚 相关资源

- [Hugging Face Transformers文档](https://huggingface.co/docs/transformers)
- [PyTorch文档](https://pytorch.org/docs/)
- [GPT-2论文](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)

## 📝 注意事项

1. **数据质量**: 训练数据的质量直接影响模型效果，建议使用高质量的金融投资问答数据
2. **合规性**: 生成的建议仅供参考，不构成实际投资建议
3. **资源消耗**: 训练会消耗较多计算资源，注意Mac的散热
4. **模型大小**: GPT-2模型文件较大（约500MB），首次下载需要时间

## 🎓 学习建议

1. 先运行完整流程，理解整个训练过程
2. 尝试修改配置，观察对训练的影响
3. 添加自己的数据，训练个性化模型
4. 阅读代码，理解模型架构和训练流程

---

**开始你的金融AI模型训练之旅！** 🚀

如有问题，请查看 `训练计划.md` 获取更详细的指导。
