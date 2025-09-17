#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试工具管理器最近命令显示功能
"""

import sys
import os

# 添加当前目录到系统路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tool_manager.main import ToolManager

def test_recent_command_display():
    """测试最近命令显示功能"""
    print("测试工具管理器最近命令显示功能")
    
    # 创建工具管理器实例
    manager = ToolManager()
    
    # 测试获取最近命令信息
    recent_command_info = manager.get_recent_command_info()
    print(f"最近命令信息: {recent_command_info}")
    
    print("测试完成")

if __name__ == "__main__":
    test_recent_command_display()