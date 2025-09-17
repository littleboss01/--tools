#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试工具管理器颜色效果
"""

import sys
import os

# 添加当前目录到系统路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tool_manager.display import display_tools, display_directories, display_commands

def test_tool_manager_colors():
    """测试工具管理器颜色效果"""
    print("测试工具管理器颜色效果")
    
    # 测试工具列表显示
    print("\n1. 工具列表显示效果:")
    tools = [
        (1, "Python", "python", "Python解释器", "3.x", 5, "2025-09-17 10:30:00"),
        (2, "Git", "git", "版本控制系统", "2.x", 3, "2025-09-16 15:45:00"),
        (3, "Node", "node", "Node.js运行时", "14.x", 8, "2025-09-17 09:20:00"),
    ]
    display_tools(tools)
    
    # 测试目录列表显示
    print("\n2. 目录列表显示效果:")
    directories = [
        (1, "/home/user/project1", "项目1目录"),
        (2, "/home/user/project2", "项目2目录"),
        (3, "/home/user/documents", "文档目录"),
    ]
    display_directories(directories)
    
    # 测试命令历史显示
    print("\n3. 命令历史显示效果:")
    commands = [
        (1, "python script.py", "2025-09-17 10:30:00"),
        (2, "git status", "2025-09-17 09:15:00"),
        (3, "node server.js", "2025-09-17 08:45:00"),
    ]
    display_commands(commands)
    
    print("\n工具管理器颜色效果测试完成")

if __name__ == "__main__":
    test_tool_manager_colors()