#!/usr/bin/env python3
# -*- coding: utf-8 -*-


def display_tools(tools):
    """显示工具列表"""
    if not tools:
        print("未找到工具")
        return
    
    print("\n工具列表:")
    print("-" * 50)
    for i, tool in enumerate(tools, 1):
        tool_id, name, path, description, version, usage_count, last_used = tool
        last_used_str = last_used.split()[0] if last_used else "从未"
        # 简洁的显示格式
        print(f"{i:2d}. {name:<12} v{version:<6} ({usage_count:2d}次,{last_used_str})")
        # if description and description != name:
        #     print(f"    {description}")


def display_directories(directories):
    """显示目录列表"""
    if not directories:
        print("未找到目录")
        return
    
    print("\n目录列表:")
    print("-" * 50)
    for i, directory in enumerate(directories, 1):
        dir_id, path, description = directory
        print(f"{i:2d}. {path}")
        if description:
            print(f"    {description}")


def display_commands(commands):
    """显示命令列表"""
    if not commands:
        print("未找到命令历史")
        return
    
    print("\n命令历史:")
    print("-" * 50)
    for i, command in enumerate(commands, 1):
        cmd_id, cmd_text, executed_at = command
        # 只显示日期部分
        date_str = executed_at.split()[0] if executed_at else ""
        print(f"{i:2d}. {cmd_text}")
        if date_str:
            print(f"    [{date_str}]")