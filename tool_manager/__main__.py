#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
使tool_manager包可以直接运行
"""

from .main import ToolManager

def main():
    """主函数"""
    manager = ToolManager()
    manager.run()

if __name__ == "__main__":
    main()