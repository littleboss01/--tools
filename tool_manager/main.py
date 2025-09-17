#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import webbrowser
from .db_manager import DatabaseManager
from .command_executor import CommandExecutor
from .display import display_tools, display_directories, display_commands


class ToolManager:
    def __init__(self, db_path='tools.db'):
        self.db_manager = DatabaseManager(db_path)
        self.executor = CommandExecutor()
        self.init_default_tools()

    def init_default_tools(self):
        """初始化默认工具"""
        # 如果没有工具，添加一些示例工具
        recent_tools = self.db_manager.get_recent_tools(1)
        if not recent_tools:
            print("数据库为空，添加示例工具...")
            self.db_manager.add_tool("Python", "python", "Python解释器", "3.x")
            self.db_manager.add_tool("Git", "git", "版本控制系统", "2.x")
            self.db_manager.add_tool("Dir", "dir", "Windows目录列表", "Windows")
            self.db_manager.add_tool("Echo", "echo", "显示消息", "Windows")

    def get_recent_command_info(self):
        """获取最近命令的信息"""
        try:
            import sqlite3
            conn = sqlite3.connect(self.db_manager.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                SELECT c.command, t.name as tool_name
                FROM commands c
                JOIN tools t ON c.tool_id = t.id
                ORDER BY c.executed_at DESC
                LIMIT 1
            ''')
            result = cursor.fetchone()
            conn.close()
            
            if result:
                command, tool_name = result
                # 截取命令的前20个字符，避免显示过长
                short_command = command[:20] + "..." if len(command) > 20 else command
                return f"{tool_name} {short_command}"
            else:
                return "无历史命令"
        except Exception as e:
            return "获取命令失败"

    def run(self):
        """运行工具管理器主循环"""
        while True:
            print("\n" + "="*50)
            print("常用工具管理器")
            print("="*50)
            
            # 显示最近使用的工具
            tools = self.db_manager.get_recent_tools(10)
            display_tools(tools)
            
            # 获取最近命令信息
            recent_command_info = self.get_recent_command_info()
            
            # 显示额外选项
            print("\n额外选项:")
            print(f"r - 直接运行最近一条命令: {recent_command_info}")
            print("w - 启动Web服务并打开浏览器")
            
            # 获取用户输入
            user_input = input("请输入工具序号或搜索关键词 (输入 'q' 退出): ").strip()
            
            # 如果没有输入，默认选择第一个工具
            if not user_input:
                user_input = "1"
                print("未输入内容，使用默认选项: 1")
            
            # 处理额外选项
            if user_input.lower() == 'r':
                self.run_recent_command()
                continue
            elif user_input.lower() == 'w':
                self.start_web_service()
                continue
            elif user_input.lower() == 'q':
                print("再见!")
                break
            
            # 处理用户输入
            selected_tool = None
            if user_input.isdigit():
                # 按序号选择
                index = int(user_input) - 1
                if 0 <= index < len(tools):
                    selected_tool = tools[index]
                else:
                    print("无效的序号!")
                    continue
            else:
                # 模糊搜索
                search_results = self.db_manager.search_tools(user_input)
                if search_results:
                    display_tools(search_results)
                    choice = input("请输入工具序号: ").strip()
                    if choice.isdigit():
                        index = int(choice) - 1
                        if 0 <= index < len(search_results):
                            selected_tool = search_results[index]
                        else:
                            print("无效的序号!")
                            continue
                    else:
                        print("请输入有效的序号!")
                        continue
                else:
                    print("未找到匹配的工具!")
                    continue
            
            if selected_tool:
                self.handle_tool_selection(selected_tool)

    def handle_tool_selection(self, selected_tool):
        """处理工具选择"""
        tool_id, name, path, description, version, usage_count, last_used = selected_tool
        print(f"\n已选择工具: {name}")
        
        # 更新工具使用记录
        self.db_manager.update_tool_usage(tool_id)
        
        # 获取最近使用的目录
        directories = self.db_manager.get_recent_directories_for_tool(tool_id, 10)
        display_directories(directories)
        
        # 获取目录选择
        selected_directory = None
        directory_id = None
        
        while selected_directory is None:
            dir_choice = input("请输入目录序号或输入新目录路径: ").strip()
            
            # 如果没有输入，默认选择第一个目录或当前目录
            if not dir_choice:
                if directories:
                    selected_directory = directories[0]  # 选择第一个目录
                    directory_id = selected_directory[0]
                    print("未输入内容，使用默认选项: 第一个目录")
                else:
                    # 使用当前目录
                    current_dir = os.getcwd()
                    selected_directory = (None, current_dir, "当前目录")
                    # 添加到目录表
                    self.db_manager.add_directory(current_dir)
                    # 获取目录ID
                    import sqlite3
                    conn = sqlite3.connect('tools.db')
                    cursor = conn.cursor()
                    cursor.execute('SELECT id FROM directories WHERE path = ?', (current_dir,))
                    result = cursor.fetchone()
                    if result:
                        directory_id = result[0]
                    conn.close()
                    print(f"未输入内容，使用当前目录: {current_dir}")
                break
            
            if dir_choice.isdigit():
                # 按序号选择
                index = int(dir_choice) - 1
                if 0 <= index < len(directories):
                    selected_directory = directories[index]
                    directory_id = selected_directory[0]
                else:
                    print("无效的序号!")
                    # 询问是否重新输入
                    retry = input("是否重新输入? (y/N): ").strip().lower()
                    if retry != 'y':
                        break
            else:
                # 使用输入的路径
                if os.path.exists(dir_choice):
                    selected_directory = (None, dir_choice, "")
                    # 添加到目录表
                    self.db_manager.add_directory(dir_choice)
                    # 获取目录ID
                    import sqlite3
                    conn = sqlite3.connect('tools.db')
                    cursor = conn.cursor()
                    cursor.execute('SELECT id FROM directories WHERE path = ?', (dir_choice,))
                    result = cursor.fetchone()
                    if result:
                        directory_id = result[0]
                    conn.close()
                else:
                    # 如果目录不存在，询问用户是否创建
                    create_dir = input(f"目录 '{dir_choice}' 不存在，是否创建? (y/N): ").strip().lower()
                    if create_dir == 'y':
                        try:
                            os.makedirs(dir_choice, exist_ok=True)
                            selected_directory = (None, dir_choice, "")
                            # 添加到目录表
                            self.db_manager.add_directory(dir_choice)
                            # 获取目录ID
                            import sqlite3
                            conn = sqlite3.connect('tools.db')
                            cursor = conn.cursor()
                            cursor.execute('SELECT id FROM directories WHERE path = ?', (dir_choice,))
                            result = cursor.fetchone()
                            if result:
                                directory_id = result[0]
                            conn.close()
                            print(f"目录 '{dir_choice}' 创建成功!")
                        except Exception as e:
                            print(f"创建目录失败: {e}")
                            return
                    else:
                        # 使用当前目录
                        current_dir = os.getcwd()
                        selected_directory = (None, current_dir, "当前目录")
                        # 添加到目录表
                        self.db_manager.add_directory(current_dir)
                        # 获取目录ID
                        import sqlite3
                        conn = sqlite3.connect('tools.db')
                        cursor = conn.cursor()
                        cursor.execute('SELECT id FROM directories WHERE path = ?', (current_dir,))
                        result = cursor.fetchone()
                        if result:
                            directory_id = result[0]
                        conn.close()
                        print(f"使用当前目录: {current_dir}")
                        break
        
        if selected_directory:
            self.handle_directory_selection(tool_id, directory_id, selected_directory, path)

    def handle_directory_selection(self, tool_id, directory_id, selected_directory, tool_path):
        """处理目录选择"""
        dir_path = selected_directory[1]
        print(f"\n已选择目录: {dir_path}")
        
        # 获取最近的命令
        commands = []
        if directory_id:
            commands = self.db_manager.get_recent_commands(tool_id, directory_id, 10)
            display_commands(commands)
        
        # 获取命令输入
        cmd_input = input(f"请输入要执行的命令序号或自定义命令 (默认使用工具路径 '{tool_path}'): ").strip()
        
        command = tool_path  # 默认命令
        if cmd_input:
            if cmd_input.isdigit():
                # 按序号选择历史命令
                index = int(cmd_input) - 1
                if 0 <= index < len(commands):
                    command = commands[index][1]  # commands[index][1] 是命令文本
                else:
                    print("无效的命令序号，使用自定义命令")
                    command = cmd_input
            else:
                # 使用自定义命令
                command = cmd_input
        
        # 记录命令
        if directory_id:
            self.db_manager.add_command(tool_id, directory_id, command)
        
        # 确认执行
        confirm = input(f"确认执行命令 '{command}' 在目录 '{dir_path}'? (y/N): ").strip().lower()
        # 如果没有输入，默认选择'y'
        if not confirm:
            confirm = 'y'
            print("未输入内容，使用默认选项: y")
        
        if confirm == 'y':
            print(f"正在执行命令: {command}")
            success, output = self.executor.execute_command(tool_path+" "+command, dir_path)
            
            # 显示执行结果
            if output:
                print("命令输出:")
                print(output)
            
            # 询问是否继续
            continue_choice = input("\n按回车键继续，输入 'q' 退出: ").strip().lower()
            # 如果没有输入，默认选择继续
            if not continue_choice:
                continue_choice = ''
                print("未输入内容，使用默认选项: 继续")
            
            if continue_choice == 'q':
                print("再见!")
                sys.exit(0)
        else:
            print("命令未执行")

    def run_recent_command(self):
        """直接运行最近一条命令"""
        # 获取最近的命令记录
        import sqlite3
        conn = sqlite3.connect(self.db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT c.command, t.path, d.path as dir_path, t.name as tool_name
            FROM commands c
            JOIN tools t ON c.tool_id = t.id
            JOIN directories d ON c.directory_id = d.id
            ORDER BY c.executed_at DESC
            LIMIT 1
        ''')
        result = cursor.fetchone()
        conn.close()
        
        if result:
            command, tool_path, dir_path, tool_name = result
            print(f"\n最近命令详情:")
            print(f"工具: {tool_name}")
            print(f"目录: {dir_path}")
            print(f"命令: {command}")
            
            # 确认执行
            confirm = input("确认执行最近的命令? (y/N): ").strip().lower()
            if confirm == 'y' or (not confirm):  # 默认选择y
                print(f"正在执行命令: {tool_path} {command}")
                success, output = self.executor.execute_command(tool_path + " " + command, dir_path)
                
                # 显示执行结果
                if output:
                    print("命令输出:")
                    print(output)
                
                print("\n命令执行完成!")
            else:
                print("命令未执行")
        else:
            print("没有找到最近的命令记录")

    def start_web_service(self):
        """启动Web服务并打开浏览器"""
        try:
            print("\n正在启动Web服务...")
            # 导入web_app模块
            import web_app
            
            # 在新线程中启动Web服务
            import threading
            web_thread = threading.Thread(target=lambda: web_app.app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False))
            web_thread.daemon = True
            web_thread.start()
            
            # 等待服务启动
            import time
            time.sleep(2)
            
            # 打开默认浏览器
            print("正在打开浏览器...")
            webbrowser.open('http://127.0.0.1:5000')
            
            print("Web服务已启动，浏览器已打开!")
            print("请在浏览器中访问 http://127.0.0.1:5000")
            print("按回车键返回主菜单...")
            input()
        except Exception as e:
            print(f"启动Web服务时出错: {e}")
