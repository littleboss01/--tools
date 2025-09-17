#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
import platform
import sys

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
            print(f"{Colors.OKBLUE}执行命令:{Colors.ENDC} {Colors.BOLD}{command}{Colors.ENDC}")
            print(f"{Colors.OKBLUE}在目录:{Colors.ENDC} {Colors.WARNING}{directory}{Colors.ENDC}")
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
                    print(f"{Colors.OKGREEN}{line}{Colors.ENDC}")
                    output_lines.append(line)
            
            # 等待进程结束
            return_code = process.poll()
            
            # 返回原目录
            os.chdir(original_dir)
            
            print("-" * 50)
            if return_code == 0:
                print(f"{Colors.OKGREEN}命令执行成功{Colors.ENDC}")
            else:
                print(f"{Colors.FAIL}命令执行失败，返回码: {return_code}{Colors.ENDC}")
                
            return return_code == 0, '\n'.join(output_lines)
        except Exception as e:
            print(f"{Colors.FAIL}执行命令时出错: {e}{Colors.ENDC}")
            # 确保返回原目录
            try:
                os.chdir(original_dir)
            except:
                pass
            return False, str(e)