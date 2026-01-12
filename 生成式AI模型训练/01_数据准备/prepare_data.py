#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
金融投资建议数据准备脚本
"""

import json
import random
from pathlib import Path
from typing import List, Dict

# 示例金融投资建议数据
SAMPLE_DATA = [
    {
        "input": "我是一个30岁的上班族，月收入1万元，有10万元存款，想开始投资理财，应该怎么做？",
        "output": "根据您的情况，建议采用稳健型投资策略：\n1. 保留3-6个月生活费作为紧急备用金（约3-6万元）\n2. 剩余资金可以这样分配：\n   - 50%投资于货币基金或银行理财产品（低风险）\n   - 30%投资于指数基金（中风险）\n   - 20%可以尝试股票基金（中高风险）\n3. 建议每月定投2000-3000元到指数基金，长期持有\n4. 学习基础的理财知识，关注市场动态\n5. 定期评估和调整投资组合"
    },
    {
        "input": "我想投资股票，但不知道如何选择，有什么建议？",
        "output": "股票投资需要谨慎，建议如下：\n1. 先学习基础知识：了解财务报表、行业分析、技术分析等\n2. 从指数基金开始：对于新手，建议先投资沪深300、中证500等指数基金\n3. 分散投资：不要把所有资金投入单一股票，建议至少持有5-10只不同行业的股票\n4. 长期投资：避免频繁交易，选择优质公司长期持有\n5. 控制仓位：单只股票不超过总资金的20%\n6. 设置止损：明确止损点，控制风险\n7. 关注基本面：选择有良好业绩和成长性的公司"
    },
    {
        "input": "我50岁了，准备退休，应该如何规划投资？",
        "output": "50岁临近退休，投资策略应该更加保守：\n1. 资产配置建议：\n   - 60-70%投资于低风险产品（银行理财、国债、货币基金）\n   - 20-30%投资于中风险产品（债券基金、混合基金）\n   - 10%可以保留较高风险投资（股票基金）\n2. 确保有足够的退休金：计算退休后每月所需，确保有稳定收入来源\n3. 考虑年金保险：提供稳定的退休收入\n4. 医疗和健康保障：确保有足够的医疗保险\n5. 避免高风险投资：减少股票等高风险资产比例\n6. 定期评估：每年评估一次投资组合，根据市场变化调整"
    },
    {
        "input": "基金定投和一次性投资哪个更好？",
        "output": "两种方式各有优势，建议结合使用：\n1. 基金定投的优势：\n   - 分散风险：通过定期投资平滑市场波动\n   - 降低择时压力：不需要判断市场高低点\n   - 适合长期投资：适合工薪族每月固定投入\n   - 强制储蓄：帮助养成投资习惯\n2. 一次性投资的优势：\n   - 资金利用率高：如果市场处于低位，一次性投入收益可能更高\n   - 操作简单：不需要持续关注\n3. 建议策略：\n   - 对于每月有固定收入的人，建议采用定投方式\n   - 如果有一笔大额资金，可以分批投入（如分3-6个月）\n   - 结合市场情况：市场低位时可以适当增加投入"
    },
    {
        "input": "现在市场波动很大，我应该继续持有还是卖出？",
        "output": "市场波动是正常的，建议理性应对：\n1. 评估投资目标：如果是长期投资（3-5年以上），短期波动可以忽略\n2. 检查投资组合：确保资产配置合理，风险可控\n3. 不要恐慌性卖出：市场下跌时卖出往往不是好时机\n4. 考虑加仓机会：如果资金允许，市场低位可能是加仓的好时机\n5. 重新平衡：如果某些资产占比过高，可以适当调整\n6. 关注基本面：如果持有的资产基本面没有变化，可以继续持有\n7. 设置止损：如果达到预设的止损点，应该严格执行\n8. 分散投资：确保投资组合足够分散，降低单一风险"
    },
    {
        "input": "我想投资房地产，现在是不是好时机？",
        "output": "房地产投资需要综合考虑：\n1. 政策环境：关注当地房地产政策和调控措施\n2. 地理位置：选择有发展潜力的区域，关注交通、教育、医疗等配套\n3. 资金准备：房地产投资需要大量资金，确保不影响日常生活\n4. 投资目的：明确是自住还是投资，策略不同\n5. 市场周期：了解当前市场处于哪个阶段\n6. 替代方案：考虑REITs（房地产投资信托基金）作为替代\n7. 风险提示：房地产流动性较差，变现需要时间\n8. 建议：如果不是刚需，可以观望；如果刚需，选择合适时机即可"
    },
    {
        "input": "我每个月能存5000元，应该如何理财？",
        "output": "每月5000元的理财建议：\n1. 建立紧急备用金：先存够3-6个月生活费\n2. 每月定投计划：\n   - 2000元定投指数基金（长期投资）\n   - 1500元投资货币基金或银行理财（灵活资金）\n   - 1000元可以尝试股票基金或混合基金\n   - 500元作为学习投资（可以尝试更高风险产品）\n3. 保险配置：确保有基本的医疗保险和意外险\n4. 持续学习：每月用部分资金学习理财知识\n5. 定期评估：每季度评估一次投资表现，调整策略\n6. 长期坚持：理财是长期过程，保持耐心和纪律"
    },
    {
        "input": "什么是资产配置？我应该如何配置？",
        "output": "资产配置是投资的核心策略：\n1. 资产配置概念：将资金分配到不同类型的资产中，以平衡风险和收益\n2. 经典配置模型（根据年龄）：\n   - 30岁以下：股票70%，债券20%，现金10%\n   - 30-50岁：股票60%，债券30%，现金10%\n   - 50岁以上：股票40%，债券50%，现金10%\n3. 根据风险承受能力：\n   - 保守型：股票20%，债券60%，现金20%\n   - 稳健型：股票50%，债券40%，现金10%\n   - 激进型：股票80%，债券15%，现金5%\n4. 实施步骤：\n   - 评估自己的风险承受能力\n   - 确定投资目标（短期/中期/长期）\n   - 选择合适的资产类别\n   - 定期再平衡（每年1-2次）\n5. 注意事项：分散投资，不要把所有资金投入单一资产"
    },
    {
        "input": "我应该买主动基金还是指数基金？",
        "output": "两种基金各有特点：\n1. 指数基金优势：\n   - 费用低：管理费和托管费通常较低\n   - 透明度高：跟踪特定指数，策略清晰\n   - 分散风险：投资一篮子股票\n   - 长期表现稳定：长期来看，大多数主动基金跑不赢指数\n2. 主动基金优势：\n   - 专业管理：有基金经理主动选股\n   - 灵活调整：可以根据市场变化调整策略\n   - 可能获得超额收益：优秀的基金经理可能跑赢市场\n3. 建议：\n   - 对于新手和长期投资者，建议优先选择指数基金\n   - 如果选择主动基金，要关注基金经理的历史业绩\n   - 可以组合配置：70%指数基金+30%主动基金\n   - 关注费用：选择费率较低的基金"
    },
    {
        "input": "投资理财有哪些常见的误区？",
        "output": "常见投资误区及避免方法：\n1. 误区一：追求高收益忽视风险\n   - 正确做法：理解风险与收益的关系，选择适合自己的风险水平\n2. 误区二：频繁交易\n   - 正确做法：长期持有，减少交易成本\n3. 误区三：把所有资金投入单一资产\n   - 正确做法：分散投资，降低风险\n4. 误区四：听信小道消息\n   - 正确做法：基于基本面分析，理性决策\n5. 误区五：追涨杀跌\n   - 正确做法：逆向思维，低买高卖\n6. 误区六：忽视费用\n   - 正确做法：关注管理费、交易费等成本\n7. 误区七：没有明确的投资目标\n   - 正确做法：设定清晰的投资目标和时间期限\n8. 误区八：过度自信\n   - 正确做法：保持谦逊，持续学习"
    }
]


def create_training_data(sample_data: List[Dict], num_samples: int = 100) -> List[str]:
    """
    基于样本数据生成训练数据
    通过组合和变化生成更多训练样本
    """
    training_texts = []
    
    # 直接使用样本数据
    for item in sample_data:
        text = f"问题：{item['input']}\n回答：{item['output']}"
        training_texts.append(text)
    
    # 生成更多变体（简化版，实际可以更复杂）
    variations = [
        ("我想了解", "关于"),
        ("应该如何", "怎样"),
        ("有什么建议", "能给些建议吗"),
        ("应该怎么做", "怎么做比较好"),
    ]
    
    # 扩展数据（简单复制和修改）
    for _ in range(num_samples - len(sample_data)):
        base_item = random.choice(sample_data)
        text = f"问题：{base_item['input']}\n回答：{base_item['output']}"
        training_texts.append(text)
    
    return training_texts


def save_data(data: List[str], output_file: str, split_ratio: float = None):
    """保存数据到JSONL格式"""
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    if split_ratio is None:
        # 不分割，直接保存
        with open(output_path, 'w', encoding='utf-8') as f:
            for text in data:
                json.dump({"text": text}, f, ensure_ascii=False)
                f.write('\n')
    else:
        # 分割数据
        random.shuffle(data)
        split_idx = int(len(data) * split_ratio)
        train_data = data[:split_idx]
        val_data = data[split_idx:]
        
        # 保存训练集
        train_path = output_path.parent / f"{output_path.stem}_train.jsonl"
        with open(train_path, 'w', encoding='utf-8') as f:
            for text in train_data:
                json.dump({"text": text}, f, ensure_ascii=False)
                f.write('\n')
        
        # 保存验证集
        val_path = output_path.parent / f"{output_path.stem}_val.jsonl"
        with open(val_path, 'w', encoding='utf-8') as f:
            for text in val_data:
                json.dump({"text": text}, f, ensure_ascii=False)
                f.write('\n')


def main():
    """主函数"""
    print("开始准备金融投资建议训练数据...")
    
    # 生成训练数据
    all_data = create_training_data(SAMPLE_DATA, num_samples=200)
    print(f"生成了 {len(all_data)} 条训练样本")
    
    # 划分数据集（80%训练，20%验证）
    random.shuffle(all_data)
    split_idx = int(len(all_data) * 0.8)
    train_data = all_data[:split_idx]
    val_data = all_data[split_idx:]
    
    # 保存数据
    data_dir = Path("01_数据准备/processed_data")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # 保存训练集
    train_file = data_dir / "train.jsonl"
    with open(train_file, 'w', encoding='utf-8') as f:
        for text in train_data:
            json.dump({"text": text}, f, ensure_ascii=False)
            f.write('\n')
    print(f"训练集已保存到: {train_file} ({len(train_data)} 条)")
    
    # 保存验证集
    val_file = data_dir / "val.jsonl"
    with open(val_file, 'w', encoding='utf-8') as f:
        for text in val_data:
            json.dump({"text": text}, f, ensure_ascii=False)
            f.write('\n')
    print(f"验证集已保存到: {val_file} ({len(val_data)} 条)")
    
    # 保存测试集（使用验证集的一部分）
    test_data = val_data[:len(val_data)//2]
    test_file = data_dir / "test.jsonl"
    with open(test_file, 'w', encoding='utf-8') as f:
        for text in test_data:
            json.dump({"text": text}, f, ensure_ascii=False)
            f.write('\n')
    print(f"测试集已保存到: {test_file} ({len(test_data)} 条)")
    
    print("\n数据准备完成！")
    print(f"总计: {len(all_data)} 条数据")
    print(f"  - 训练集: {len(train_data)} 条")
    print(f"  - 验证集: {len(val_data)} 条")
    print(f"  - 测试集: {len(test_data)} 条")


if __name__ == "__main__":
    main()

