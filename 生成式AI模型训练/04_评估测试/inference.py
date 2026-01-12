#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
金融投资建议模型推理脚本
"""

import sys
import yaml
from pathlib import Path
import torch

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


def main():
    """主推理函数"""
    print("=" * 50)
    print("金融投资建议模型 - 推理测试")
    print("=" * 50)
    
    # 加载配置
    config = load_config()
    
    # 初始化模型
    model = FinancialAdvisorModel(
        model_name=config['model']['model_name'],
        device=config.get('device', 'auto')
    )
    
    # 检查是否有训练好的模型
    output_config = config['output']
    base_dir = Path(__file__).parent.parent
    checkpoint_dir = base_dir / output_config['output_dir'] / output_config['model_name']
    
    if checkpoint_dir.exists():
        print(f"\n加载训练好的模型: {checkpoint_dir}")
        model.load_from_checkpoint(str(checkpoint_dir))
    else:
        print(f"\n未找到训练好的模型，使用预训练模型: {config['model']['model_name']}")
        model.load_pretrained()
    
    # 测试问题
    test_questions = [
        "我是一个25岁的年轻人，月收入8000元，有5万元存款，想开始投资，有什么建议？",
        "我想投资股票，但不知道如何选择，应该注意什么？",
        "基金定投和一次性投资哪个更好？",
        "现在市场波动很大，我应该继续持有还是卖出？",
    ]
    
    print("\n" + "=" * 50)
    print("开始生成回答...")
    print("=" * 50)
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n【问题 {i}】")
        print(f"用户: {question}")
        print("\n回答:")
        
        try:
            answer = model.generate(
                question,
                max_length=300,
                temperature=0.7,
                top_p=0.9
            )
            print(answer)
        except Exception as e:
            print(f"生成失败: {e}")
        
        print("-" * 50)
    
    # 交互式问答
    print("\n" + "=" * 50)
    print("进入交互模式（输入'quit'退出）")
    print("=" * 50)
    
    while True:
        try:
            question = input("\n请输入您的问题: ").strip()
            if question.lower() in ['quit', 'exit', '退出', 'q']:
                print("再见！")
                break
            
            if not question:
                continue
            
            print("\n生成中...")
            answer = model.generate(
                question,
                max_length=300,
                temperature=0.7,
                top_p=0.9
            )
            print(f"\n回答: {answer}")
            
        except KeyboardInterrupt:
            print("\n\n再见！")
            break
        except Exception as e:
            print(f"\n错误: {e}")


if __name__ == "__main__":
    main()

