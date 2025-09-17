#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试颜色功能
"""

import sys
import os

# 添加当前目录到系统路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tool_manager.display import display_tools, display_directories, display_commands

def test_colors():
    """测试颜色功能"""
    print("测试颜色功能")
    
    # 测试工具列表显示
    print("\n测试工具列表显示:")
    tools = [
        (1, "Python", "python", "Python解释器", "3.x", 5, "2025-09-17 10:30:00"),
        (2, "Git", "git", "版本控制系统", "2.x", 3, "2025-09-16 15:45:00"),
    ]
    display_tools(tools)
    
    # 测试目录列表显示
    print("\n测试目录列表显示:")
    directories = [
        (1, "/home/user/project1", "项目1目录"),
        (2, "/home/user/project2", "项目2目录"),
    ]
    display_directories(directories)
    
    # 测试命令历史显示
    print("\n测试命令历史显示:")
    commands = [
        (1, "python script.py", "2025-09-17 10:30:00"),
        (2, "git status", "2025-09-17 09:15:00"),
    ]
    display_commands(commands)
    
    print("\n颜色测试完成")

if __name__ == "__main__":
    test_colors()