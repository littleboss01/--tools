#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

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

def display_tools(tools):
    """显示工具列表"""
    if not tools:
        print(f"{Colors.WARNING}未找到工具{Colors.ENDC}")
        return
    
    print(f"\n{Colors.HEADER}工具列表:{Colors.ENDC}")
    print("-" * 50)
    for i, tool in enumerate(tools, 1):
        tool_id, name, path, description, version, usage_count, last_used = tool
        last_used_str = last_used.split()[0] if last_used else "从未"
        # 简洁的显示格式
        print(f"{Colors.OKGREEN}{i:2d}.{Colors.ENDC} {Colors.BOLD}{name:<12}{Colors.ENDC} v{Colors.OKBLUE}{version:<6}{Colors.ENDC} ({Colors.WARNING}{usage_count:2d}次{Colors.ENDC},{Colors.OKBLUE}{last_used_str}{Colors.ENDC})")
        # if description and description != name:
        #     print(f"    {description}")

def display_directories(directories):
    """显示目录列表"""
    if not directories:
        print(f"{Colors.WARNING}未找到目录{Colors.ENDC}")
        return
    
    print(f"\n{Colors.HEADER}目录列表:{Colors.ENDC}")
    print("-" * 50)
    for i, directory in enumerate(directories, 1):
        dir_id, path, description = directory
        print(f"{Colors.OKGREEN}{i:2d}.{Colors.ENDC} {path}")
        if description:
            print(f"    {Colors.WARNING}{description}{Colors.ENDC}")

def display_commands(commands):
    """显示命令列表"""
    if not commands:
        print(f"{Colors.WARNING}未找到命令历史{Colors.ENDC}")
        return
    
    print(f"\n{Colors.HEADER}命令历史:{Colors.ENDC}")
    print("-" * 50)
    for i, command in enumerate(commands, 1):
        cmd_id, cmd_text, executed_at = command
        # 只显示日期部分
        date_str = executed_at.split()[0] if executed_at else ""
        print(f"{Colors.OKGREEN}{i:2d}.{Colors.ENDC} {cmd_text}")
        # if date_str:
        #     print(f"    {Colors.WARNING}[{date_str}]{Colors.ENDC}")