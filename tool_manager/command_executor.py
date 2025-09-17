#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
import platform


class CommandExecutor:
    def __init__(self):
        pass

    def execute_command(self, command, directory):
        """执行命令"""
        try:
            # 保存当前目录
            original_dir = os.getcwd()
            
            # 切换到指定目录
            os.chdir(directory)
            
            # 执行命令
            print(f"执行命令: {command}")
            print(f"在目录: {directory}")
            
            # 使用系统默认编码
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            
            # 返回原目录
            os.chdir(original_dir)
            
            if result.returncode == 0:
                print("命令执行成功:")
                if result.stdout:
                    print(result.stdout)
            else:
                print("命令执行失败:")
                if result.stderr:
                    print(result.stderr)
        except Exception as e:
            print(f"执行命令时出错: {e}")