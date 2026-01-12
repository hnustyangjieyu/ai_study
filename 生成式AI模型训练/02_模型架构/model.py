#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
金融投资建议模型定义
基于GPT-2架构
"""

from transformers import GPT2LMHeadModel, GPT2Config, GPT2Tokenizer
import torch
import torch.nn as nn


class FinancialAdvisorModel:
    """金融投资建议模型封装类"""
    
    def __init__(self, model_name="gpt2", device=None):
        """
        初始化模型
        
        Args:
            model_name: 基础模型名称
            device: 设备（auto/mps/cpu）
        """
        self.model_name = model_name
        self.device = self._get_device(device)
        self.tokenizer = None
        self.model = None
        
    def _get_device(self, device):
        """自动检测设备"""
        if device == "auto":
            if torch.backends.mps.is_available():
                return torch.device("mps")  # Apple Silicon GPU
            elif torch.cuda.is_available():
                return torch.device("cuda")
            else:
                return torch.device("cpu")
        elif device == "mps":
            return torch.device("mps")
        elif device == "cpu":
            return torch.device("cpu")
        else:
            return torch.device(device)
    
    def load_pretrained(self):
        """加载预训练模型和tokenizer"""
        print(f"加载预训练模型: {self.model_name}")
        print(f"使用设备: {self.device}")
        
        self.tokenizer = GPT2Tokenizer.from_pretrained(self.model_name)
        # 添加特殊token
        self.tokenizer.pad_token = self.tokenizer.eos_token
        
        self.model = GPT2LMHeadModel.from_pretrained(self.model_name)
        self.model.to(self.device)
        
        return self.model, self.tokenizer
    
    def load_from_checkpoint(self, checkpoint_path):
        """从检查点加载模型"""
        print(f"从检查点加载模型: {checkpoint_path}")
        
        if self.tokenizer is None:
            self.tokenizer = GPT2Tokenizer.from_pretrained(self.model_name)
            self.tokenizer.pad_token = self.tokenizer.eos_token
        
        self.model = GPT2LMHeadModel.from_pretrained(checkpoint_path)
        self.model.to(self.device)
        
        return self.model, self.tokenizer
    
    def generate(self, prompt, max_length=200, temperature=0.7, top_p=0.9):
        """
        生成回答
        
        Args:
            prompt: 输入问题
            max_length: 最大生成长度
            temperature: 温度参数（控制随机性）
            top_p: 核采样参数
        """
        if self.model is None or self.tokenizer is None:
            raise ValueError("模型未加载，请先调用load_pretrained()或load_from_checkpoint()")
        
        # 添加问题前缀
        full_prompt = f"问题：{prompt}\n回答："
        
        # 编码输入
        inputs = self.tokenizer.encode(full_prompt, return_tensors="pt").to(self.device)
        
        # 生成
        with torch.no_grad():
            outputs = self.model.generate(
                inputs,
                max_length=max_length,
                temperature=temperature,
                top_p=top_p,
                do_sample=True,
                pad_token_id=self.tokenizer.eos_token_id,
                eos_token_id=self.tokenizer.eos_token_id,
            )
        
        # 解码输出
        generated_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # 提取回答部分
        if "回答：" in generated_text:
            answer = generated_text.split("回答：")[-1].strip()
        else:
            answer = generated_text[len(full_prompt):].strip()
        
        return answer

