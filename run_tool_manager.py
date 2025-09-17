#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
工具管理器启动脚本
"""

import sys
import os

# 添加当前目录到系统路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tool_manager

def main():
    """主函数"""
    manager = tool_manager.ToolManager()
    manager.run()

if __name__ == "__main__":
    main()