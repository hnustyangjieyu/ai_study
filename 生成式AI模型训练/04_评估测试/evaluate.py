#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
模型评估脚本
"""

import json
import sys
import yaml
from pathlib import Path
import torch
from tqdm import tqdm

# 添加项目路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "02_模型架构"))
from model import FinancialAdvisorModel


def load_config(config_path="config.yaml"):
    """加载配置"""
    config_file = Path(__file__).parent.parent / config_path
    with open(config_file, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    return config


def evaluate_model(model, test_file, num_samples=10):
    """评估模型"""
    print(f"加载测试数据: {test_file}")
    
    test_data = []
    with open(test_file, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f):
            if i >= num_samples:
                break
            data = json.loads(line)
            test_data.append(data['text'])
    
    print(f"评估 {len(test_data)} 个样本\n")
    
    results = []
    for i, text in enumerate(tqdm(test_data, desc="评估中")):
        # 提取问题（简单提取，实际可以更复杂）
        if "问题：" in text and "回答：" in text:
            question = text.split("问题：")[1].split("回答：")[0].strip()
            ground_truth = text.split("回答：")[1].strip()
        else:
            continue
        
        # 生成回答
        try:
            generated = model.generate(
                question,
                max_length=300,
                temperature=0.7,
                top_p=0.9
            )
            
            results.append({
                'question': question,
                'ground_truth': ground_truth[:100] + '...' if len(ground_truth) > 100 else ground_truth,
                'generated': generated[:100] + '...' if len(generated) > 100 else generated,
            })
        except Exception as e:
            print(f"生成失败: {e}")
    
    # 打印结果
    print("\n" + "=" * 50)
    print("评估结果")
    print("=" * 50)
    
    for i, result in enumerate(results, 1):
        print(f"\n【样本 {i}】")
        print(f"问题: {result['question']}")
        print(f"\n标准答案（前100字）:\n{result['ground_truth']}")
        print(f"\n生成答案（前100字）:\n{result['generated']}")
        print("-" * 50)
    
    return results


def main():
    """主评估函数"""
    print("=" * 50)
    print("模型评估")
    print("=" * 50)
    
    # 加载配置
    config = load_config()
    
    # 初始化模型
    model = FinancialAdvisorModel(
        model_name=config['model']['model_name'],
        device=config.get('device', 'auto')
    )
    
    # 加载模型
    output_config = config['output']
    base_dir = Path(__file__).parent.parent
    checkpoint_dir = base_dir / output_config['output_dir'] / output_config['model_name']
    
    if checkpoint_dir.exists():
        print(f"\n加载训练好的模型: {checkpoint_dir}")
        model.load_from_checkpoint(str(checkpoint_dir))
    else:
        print(f"\n未找到训练好的模型，使用预训练模型进行评估")
        model.load_pretrained()
    
    # 加载测试数据
    test_file = base_dir / config['data']['test_file']
    
    if not test_file.exists():
        print(f"\n错误: 测试数据文件不存在: {test_file}")
        return
    
    # 评估
    results = evaluate_model(model, test_file, num_samples=10)
    
    # 保存结果
    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)
    results_file = results_dir / "evaluation_results.json"
    
    with open(results_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print(f"\n评估结果已保存到: {results_file}")


if __name__ == "__main__":
    main()

