#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
金融投资建议模型训练脚本
"""

import os
import json
import yaml
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    GPT2LMHeadModel,
    GPT2Tokenizer,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling
)
from pathlib import Path
from tqdm import tqdm
import sys

class FinancialDataset(Dataset):
    """金融投资建议数据集"""
    
    def __init__(self, file_path, tokenizer, max_length=512, max_samples=None):
        """
        初始化数据集
        
        Args:
            file_path: 数据文件路径
            tokenizer: tokenizer
            max_length: 最大序列长度
            max_samples: 最大样本数（None表示使用全部）
        """
        self.tokenizer = tokenizer
        self.max_length = max_length
        self.texts = []
        
        print(f"加载数据: {file_path}")
        with open(file_path, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f):
                if max_samples and i >= max_samples:
                    break
                data = json.loads(line)
                self.texts.append(data['text'])
        
        print(f"加载了 {len(self.texts)} 条数据")
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = self.texts[idx]
        
        # 编码文本
        encoding = self.tokenizer(
            text,
            truncation=True,
            max_length=self.max_length,
            padding='max_length',
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten()
        }


def get_device():
    """自动检测设备"""
    if torch.backends.mps.is_available():
        return torch.device("mps")
    elif torch.cuda.is_available():
        return torch.device("cuda")
    else:
        return torch.device("cpu")


def load_config(config_path="config.yaml"):
    """加载配置文件"""
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    return config


def main():
    """主训练函数"""
    print("=" * 50)
    print("金融投资建议模型训练")
    print("=" * 50)
    
    # 加载配置
    config_path = Path(__file__).parent.parent / "config.yaml"
    config = load_config(config_path)
    
    # 设备配置
    device_config = config.get('device', 'auto')
    if device_config == 'auto':
        device = get_device()
    else:
        device = torch.device(device_config)
    
    print(f"\n使用设备: {device}")
    
    # 模型配置
    model_name = config['model']['model_name']
    max_length = config['model']['max_length']
    
    # 加载tokenizer和模型
    print(f"\n加载模型: {model_name}")
    tokenizer = GPT2Tokenizer.from_pretrained(model_name)
    tokenizer.pad_token = tokenizer.eos_token
    
    model = GPT2LMHeadModel.from_pretrained(model_name)
    model.to(device)
    
    # 打印模型信息
    num_params = sum(p.numel() for p in model.parameters())
    print(f"模型参数量: {num_params / 1e6:.2f}M")
    
    # 加载数据
    data_config = config['data']
    base_dir = Path(__file__).parent.parent
    
    train_file = base_dir / data_config['train_file']
    val_file = base_dir / data_config['val_file']
    
    if not train_file.exists():
        print(f"\n错误: 训练数据文件不存在: {train_file}")
        print("请先运行: python 01_数据准备/prepare_data.py")
        return
    
    print(f"\n加载训练数据...")
    train_dataset = FinancialDataset(
        train_file,
        tokenizer,
        max_length=max_length,
        max_samples=config['data'].get('max_samples')
    )
    
    print(f"加载验证数据...")
    val_dataset = FinancialDataset(
        val_file,
        tokenizer,
        max_length=max_length,
        max_samples=config['data'].get('max_samples')
    )
    
    # 数据整理器
    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False  # GPT-2是自回归模型，不使用MLM
    )
    
    # 训练配置
    training_config = config['training']
    output_config = config['output']
    
    output_dir = base_dir / output_config['output_dir']
    output_dir.mkdir(parents=True, exist_ok=True)
    
    training_args = TrainingArguments(
        output_dir=str(output_dir),
        num_train_epochs=training_config['num_epochs'],
        per_device_train_batch_size=training_config['batch_size'],
        per_device_eval_batch_size=training_config['batch_size'],
        learning_rate=training_config['learning_rate'],
        warmup_steps=training_config['warmup_steps'],
        logging_steps=training_config['logging_steps'],
        eval_steps=training_config['eval_steps'],
        save_steps=training_config['save_steps'],
        evaluation_strategy="steps",
        save_strategy="steps",
        load_best_model_at_end=True,
        gradient_accumulation_steps=training_config['gradient_accumulation_steps'],
        fp16=False,  # Mac MPS不支持fp16，使用fp32
        report_to=None,  # 不使用wandb等外部工具
        remove_unused_columns=False,
    )
    
    # 创建Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        data_collator=data_collator,
    )
    
    # 开始训练
    print("\n" + "=" * 50)
    print("开始训练...")
    print("=" * 50)
    
    trainer.train()
    
    # 保存最终模型
    final_model_dir = output_dir / output_config['model_name']
    print(f"\n保存模型到: {final_model_dir}")
    trainer.save_model(str(final_model_dir))
    tokenizer.save_pretrained(str(final_model_dir))
    
    print("\n训练完成！")
    print(f"模型保存在: {final_model_dir}")


if __name__ == "__main__":
    main()

