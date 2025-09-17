#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试颜色功能
"""

import sys
import os

# 添加当前目录到系统路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 检查是否在Windows上运行
is_windows = os.name == 'nt'

# 定义颜色代码
class Colors:
    if is_windows:
        # Windows命令行颜色支持
        try:
            # 尝试启用Windows ANSI支持
            import ctypes
            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
            HEADER = '\033[95m'
            OKBLUE = '\033[94m'
            OKGREEN = '\033[92m'
            WARNING = '\033[93m'
            FAIL = '\033[91m'
            ENDC = '\033[0m'  # 结束颜色
            BOLD = '\033[1m'
            UNDERLINE = '\033[4m'
        except:
            # 如果无法启用ANSI支持，禁用颜色
            HEADER = ''
            OKBLUE = ''
            OKGREEN = ''
            WARNING = ''
            FAIL = ''
            ENDC = ''
            BOLD = ''
            UNDERLINE = ''
    else:
        # 非Windows系统颜色支持
        HEADER = '\033[95m'
        OKBLUE = '\033[94m'
        OKGREEN = '\033[92m'
        WARNING = '\033[93m'
        FAIL = '\033[91m'
        ENDC = '\033[0m'  # 结束颜色
        BOLD = '\033[1m'
        UNDERLINE = '\033[4m'

def test_colors():
    """测试颜色功能"""
    print("测试颜色功能")
    
    # 测试各种颜色
    print(f"{Colors.HEADER}这是标题颜色{Colors.ENDC}")
    print(f"{Colors.OKBLUE}这是蓝色{Colors.ENDC}")
    print(f"{Colors.OKGREEN}这是绿色{Colors.ENDC}")
    print(f"{Colors.WARNING}这是警告颜色{Colors.ENDC}")
    print(f"{Colors.FAIL}这是错误颜色{Colors.ENDC}")
    print(f"{Colors.BOLD}这是粗体{Colors.ENDC}")
    print(f"{Colors.UNDERLINE}这是下划线{Colors.ENDC}")
    
    # 测试组合颜色
    print(f"{Colors.OKGREEN}{Colors.BOLD}绿色粗体文本{Colors.ENDC}")
    print(f"{Colors.WARNING}{Colors.UNDERLINE}警告下划线文本{Colors.ENDC}")
    
    print("\n颜色测试完成")

if __name__ == "__main__":
    test_colors()