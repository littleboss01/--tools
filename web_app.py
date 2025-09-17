#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
工具管理器Web界面
基于Flask框架实现
"""

from flask import Flask, render_template, request, jsonify
import os
import sys
import sqlite3
import tkinter as tk
from tkinter import filedialog

# 添加当前目录到系统路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tool_manager.db_manager import DatabaseManager

app = Flask(__name__, 
            template_folder='templates',
            static_folder='static')

# 初始化数据库管理器
db_manager = DatabaseManager()

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/tools')
def tools_page():
    """工具管理页面"""
    return render_template('tools.html')

@app.route('/directories')
def directories_page():
    """目录管理页面"""
    return render_template('directories.html')

@app.route('/commands')
def commands_page():
    """命令管理页面"""
    return render_template('commands.html')

# API路由
@app.route('/api/tools', methods=['GET'])
def get_tools():
    """获取所有工具"""
    try:
        tools = db_manager.get_recent_tools(100)  # 获取所有工具
        tools_list = []
        for tool in tools:
            tools_list.append({
                'id': tool[0],
                'name': tool[1],
                'path': tool[2],
                'description': tool[3],
                'version': tool[4],
                'usage_count': tool[5],
                'last_used': tool[6]
            })
        return jsonify({'success': True, 'data': tools_list})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/tools/<int:tool_id>', methods=['GET'])
def get_tool(tool_id):
    """获取单个工具详情"""
    try:
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, name, path, description, version, usage_count, last_used
            FROM tools
            WHERE id = ?
        ''', (tool_id,))
        tool = cursor.fetchone()
        conn.close()
        
        if tool:
            tool_data = {
                'id': tool[0],
                'name': tool[1],
                'path': tool[2],
                'description': tool[3],
                'version': tool[4],
                'usage_count': tool[5],
                'last_used': tool[6]
            }
            return jsonify({'success': True, 'data': tool_data})
        else:
            return jsonify({'success': False, 'error': '工具不存在'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/tools', methods=['POST'])
def add_tool():
    """添加工具"""
    try:
        data = request.get_json()
        name = data.get('name')
        path = data.get('path')
        description = data.get('description', '')
        version = data.get('version', '')
        
        db_manager.add_tool(name, path, description, version)
        return jsonify({'success': True, 'message': '工具添加成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/tools/<int:tool_id>', methods=['PUT'])
def update_tool(tool_id):
    """更新工具"""
    try:
        data = request.get_json()
        name = data.get('name')
        path = data.get('path')
        description = data.get('description', '')
        version = data.get('version', '')
        
        # 实现更新逻辑
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE tools 
            SET name=?, path=?, description=?, version=?
            WHERE id=?
        ''', (name, path, description, version, tool_id))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': '工具更新成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/tools/<int:tool_id>', methods=['DELETE'])
def delete_tool(tool_id):
    """删除工具"""
    try:
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tools WHERE id=?', (tool_id,))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': '工具删除成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/directories', methods=['GET'])
def get_directories():
    """获取所有目录"""
    try:
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT id, path, description FROM directories')
        directories = cursor.fetchall()
        conn.close()
        
        directories_list = []
        for directory in directories:
            directories_list.append({
                'id': directory[0],
                'path': directory[1],
                'description': directory[2]
            })
        
        return jsonify({'success': True, 'data': directories_list})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/directories/<int:directory_id>', methods=['GET'])
def get_directory(directory_id):
    """获取单个目录详情"""
    try:
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, path, description
            FROM directories
            WHERE id = ?
        ''', (directory_id,))
        directory = cursor.fetchone()
        conn.close()
        
        if directory:
            directory_data = {
                'id': directory[0],
                'path': directory[1],
                'description': directory[2]
            }
            return jsonify({'success': True, 'data': directory_data})
        else:
            return jsonify({'success': False, 'error': '目录不存在'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/directories', methods=['POST'])
def add_directory():
    """添加目录"""
    try:
        data = request.get_json()
        path = data.get('path')
        description = data.get('description', '')
        
        db_manager.add_directory(path, description)
        return jsonify({'success': True, 'message': '目录添加成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/directories/<int:directory_id>', methods=['PUT'])
def update_directory(directory_id):
    """更新目录"""
    try:
        data = request.get_json()
        path = data.get('path')
        description = data.get('description', '')
        
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE directories 
            SET path=?, description=?
            WHERE id=?
        ''', (path, description, directory_id))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': '目录更新成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/directories/<int:directory_id>', methods=['DELETE'])
def delete_directory(directory_id):
    """删除目录"""
    try:
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM directories WHERE id=?', (directory_id,))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': '目录删除成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/commands', methods=['GET'])
def get_commands():
    """获取所有命令"""
    try:
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT c.id, t.name, d.path, c.command, c.executed_at
            FROM commands c
            JOIN tools t ON c.tool_id = t.id
            JOIN directories d ON c.directory_id = d.id
            ORDER BY c.executed_at DESC
        ''')
        commands = cursor.fetchall()
        conn.close()
        
        commands_list = []
        for command in commands:
            commands_list.append({
                'id': command[0],
                'tool_name': command[1],
                'directory_path': command[2],
                'command': command[3],
                'executed_at': command[4]
            })
        
        return jsonify({'success': True, 'data': commands_list})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/commands/<int:command_id>', methods=['DELETE'])
def delete_command(command_id):
    """删除命令"""
    try:
        conn = sqlite3.connect(db_manager.db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM commands WHERE id=?', (command_id,))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': '命令删除成功'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/select-directory', methods=['POST'])
def select_directory():
    """选择目录路径"""
    try:
        # 创建一个隐藏的tkinter窗口用于选择目录
        root = tk.Tk()
        root.withdraw()  # 隐藏主窗口
        root.attributes('-topmost', True)  # 置于顶层
        
        # 打开目录选择对话框
        directory_path = filedialog.askdirectory(title="选择目录")
        
        # 销毁窗口
        root.destroy()
        
        if directory_path:
            return jsonify({'success': True, 'path': directory_path})
        else:
            return jsonify({'success': False, 'message': '未选择目录'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/select-file', methods=['POST'])
def select_file():
    """选择文件路径"""
    try:
        # 创建一个隐藏的tkinter窗口用于选择文件
        root = tk.Tk()
        root.withdraw()  # 隐藏主窗口
        root.attributes('-topmost', True)  # 置于顶层
        
        # 打开文件选择对话框
        file_path = filedialog.askopenfilename(title="选择文件")
        
        # 销毁窗口
        root.destroy()
        
        if file_path:
            return jsonify({'success': True, 'path': file_path})
        else:
            return jsonify({'success': False, 'message': '未选择文件'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)