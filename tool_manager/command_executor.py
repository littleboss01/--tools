#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
import platform
import sys


class CommandExecutor:
    def __init__(self):
        pass

    def execute_command(self, command, directory):
        """执行命令并显示执行过程和结果"""
        try:
            # 保存当前目录
            original_dir = os.getcwd()
            
            # 切换到指定目录
            os.chdir(directory)
            
            # 执行命令
            print(f"执行命令: {command}")
            print(f"在目录: {directory}")
            print("-" * 50)
            
            # 使用系统默认编码，实时输出命令执行过程
            process = subprocess.Popen(
                command, 
                shell=True, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # 实时输出命令执行结果
            output_lines = []
            while True:
                output = process.stdout.readline()
                if output == '' and process.poll() is not None:
                    break
                if output:
                    line = output.rstrip()  # 保持原始格式，只移除行尾换行符
                    print(line)
                    output_lines.append(line)
            
            # 等待进程结束
            return_code = process.poll()
            
            # 返回原目录
            os.chdir(original_dir)
            
            print("-" * 50)
            if return_code == 0:
                print("命令执行成功")
            else:
                print(f"命令执行失败，返回码: {return_code}")
                
            return return_code == 0, '\n'.join(output_lines)
        except Exception as e:
            print(f"执行命令时出错: {e}")
            # 确保返回原目录
            try:
                os.chdir(original_dir)
            except:
                pass
            return False, str(e)