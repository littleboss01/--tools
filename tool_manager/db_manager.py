#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
from datetime import datetime
import os


class DatabaseManager:
    def __init__(self, db_path='tools.db'):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """初始化数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建工具表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tools (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                path TEXT NOT NULL,
                description TEXT,
                version TEXT,
                usage_count INTEGER DEFAULT 0,
                last_used TIMESTAMP
            )
        ''')
        
        # 创建目录表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS directories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                path TEXT NOT NULL UNIQUE,
                description TEXT
            )
        ''')
        
        # 创建命令表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS commands (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tool_id INTEGER,
                directory_id INTEGER,
                command TEXT,
                executed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (tool_id) REFERENCES tools (id),
                FOREIGN KEY (directory_id) REFERENCES directories (id)
            )
        ''')
        
        conn.commit()
        conn.close()

    def add_tool(self, name, path, description='', version=''):
        """添加工具"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO tools (name, path, description, version, usage_count, last_used)
            VALUES (?, ?, ?, ?, 0, NULL)
        ''', (name, path, description, version))
        conn.commit()
        conn.close()

    def get_recent_tools(self, limit=10):
        """获取最近使用的工具"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, name, path, description, version, usage_count, last_used
            FROM tools
            ORDER BY last_used DESC
            LIMIT ?
        ''', (limit,))
        tools = cursor.fetchall()
        conn.close()
        return tools

    def search_tools(self, keyword):
        """模糊搜索工具"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, name, path, description, version, usage_count, last_used
            FROM tools
            WHERE name LIKE ? OR description LIKE ? OR path LIKE ?
            ORDER BY usage_count DESC
        ''', (f'%{keyword}%', f'%{keyword}%', f'%{keyword}%'))
        tools = cursor.fetchall()
        conn.close()
        return tools

    def update_tool_usage(self, tool_id):
        """更新工具使用次数和时间"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE tools
            SET usage_count = usage_count + 1, last_used = ?
            WHERE id = ?
        ''', (datetime.now(), tool_id))
        conn.commit()
        conn.close()

    def add_directory(self, path, description=''):
        """添加目录"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO directories (path, description)
                VALUES (?, ?)
            ''', (path, description))
            conn.commit()
        except sqlite3.IntegrityError:
            # 目录已存在
            pass
        conn.close()

    def get_recent_directories_for_tool(self, tool_id, limit=10):
        """获取工具最近使用的目录"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT DISTINCT d.id, d.path, d.description
            FROM directories d
            JOIN commands c ON d.id = c.directory_id
            WHERE c.tool_id = ?
            ORDER BY c.executed_at DESC
            LIMIT ?
        ''', (tool_id, limit))
        directories = cursor.fetchall()
        conn.close()
        return directories

    def add_command(self, tool_id, directory_id, command):
        """添加命令记录，去重相同命令"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 检查是否已存在相同的命令记录（相同tool_id, directory_id, command）
        cursor.execute('''
            SELECT id FROM commands 
            WHERE tool_id = ? AND directory_id = ? AND command = ?
            ORDER BY executed_at DESC
            LIMIT 1
        ''', (tool_id, directory_id, command))
        
        existing_command = cursor.fetchone()
        
        if existing_command:
            # 如果存在相同的命令，更新执行时间而不是插入新记录
            cursor.execute('''
                UPDATE commands 
                SET executed_at = CURRENT_TIMESTAMP 
                WHERE id = ?
            ''', (existing_command[0],))
        else:
            # 如果不存在相同的命令，插入新记录
            cursor.execute('''
                INSERT INTO commands (tool_id, directory_id, command)
                VALUES (?, ?, ?)
            ''', (tool_id, directory_id, command))
        
        conn.commit()
        conn.close()

    def get_recent_commands(self, tool_id, directory_id, limit=10):
        """获取工具在指定目录的最近命令"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, command, executed_at
            FROM commands
            WHERE tool_id = ? AND directory_id = ?
            ORDER BY executed_at DESC
            LIMIT ?
        ''', (tool_id, directory_id, limit))
        commands = cursor.fetchall()
        conn.close()
        return commands