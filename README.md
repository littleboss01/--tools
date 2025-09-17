# 常用工具管理器使用说明

[English Version](README_EN.md)

## 简介

常用工具管理器是一个基于Python和SQLite3的命令行工具，用于管理常用工具及其使用记录。它可以：

1. 存储工具信息（名称、路径、描述、版本、使用次数、最后使用时间）
2. 记录工作目录
3. 保存命令历史
4. 快速访问最近使用的工具和目录

## 项目结构

```
常用tools/
├── tool_manager/              # 工具管理器包
│   ├── __init__.py           # 包初始化文件
│   ├── __main__.py           # 包主入口
│   ├── db_manager.py         # 数据库管理模块
│   ├── command_executor.py   # 命令执行模块
│   ├── display.py            # 显示模块
│   └── main.py               # 主程序模块
├── templates/                # Web界面模板
│   ├── index.html           # 主页
│   ├── tools.html           # 工具管理页面
│   ├── directories.html     # 目录管理页面
│   └── commands.html        # 命令管理页面
├── static/                   # Web静态资源
│   ├── css/                 # CSS样式文件
│   │   └── style.css       # 自定义样式
│   └── js/                  # JavaScript文件
│       ├── tools.js        # 工具管理脚本
│       ├── directories.js   # 目录管理脚本
│       └── commands.js     # 命令管理脚本
├── run_tool_manager.py       # 命令行启动脚本
├── web_app.py                # Web应用主文件
├── start_tool_manager.bat    # 命令行启动批处理文件
├── start_web_app.bat         # Web界面启动批处理文件
├── tool_manager.py           # 原始版本工具管理器
└── tool_manager_simple.py    # 简化版本工具管理器
```

## 数据库结构

工具管理器使用SQLite3数据库存储以下信息：

1. **tools表** - 存储工具信息：
   - id: 工具ID
   - name: 工具名称
   - path: 工具路径
   - description: 工具描述
   - version: 工具版本
   - usage_count: 使用次数
   - last_used: 最后使用时间

2. **directories表** - 存储目录信息：
   - id: 目录ID
   - path: 目录路径
   - description: 目录描述

3. **commands表** - 存储命令历史：
   - id: 命令ID
   - tool_id: 工具ID（外键）
   - directory_id: 目录ID（外键）
   - command: 命令内容
   - executed_at: 执行时间

## 模块说明

### db_manager.py
负责数据库操作，包括：
- 初始化数据库表
- 工具、目录、命令的增删改查
- 搜索和排序功能

### command_executor.py
负责命令执行功能：
- 在指定目录执行命令
- 捕获命令输出和错误
- 处理目录切换

### display.py
负责显示功能：
- 显示工具列表
- 显示目录列表
- 显示命令历史

### main.py
主程序逻辑：
- 用户交互流程
- 工具选择处理
- 目录选择处理
- 命令执行流程

## 使用方法

### 命令行界面

#### 启动工具

在命令行中运行：

```bash
python run_tool_manager.py
```

或者在Windows上双击 [start_tool_manager.bat](file:///d:/project/python/%E5%B8%B8%E7%94%A8tools/start_tool_manager.bat)

#### 主要功能

1. **查看最近使用的工具**
   - 启动后会自动显示最近使用的10个工具
   - 按使用次数和最后使用时间排序

2. **选择工具**
   - 输入工具序号直接选择
   - 输入关键词模糊搜索工具

3. **选择工作目录**
   - 显示该工具最近使用过的目录
   - 输入目录序号选择
   - 输入新目录路径可创建并使用新目录

4. **执行命令**
   - 显示在该目录下执行过的最近命令
   - 输入新命令执行
   - 按回车使用工具默认路径作为命令

### Web界面

#### 启动Web界面

在命令行中运行：

```bash
python web_app.py
```

或者在Windows上双击 [start_web_app.bat](file:///d:/project/python/%E5%B8%B8%E7%94%A8tools/start_web_app.bat)

启动后在浏览器中访问：http://127.0.0.1:5000

#### Web界面功能

1. **主页** - 提供系统概览和导航
2. **工具管理** - 添加、编辑、删除工具信息
3. **目录管理** - 管理常用工作目录
4. **命令管理** - 查看和清理命令历史

### 示例操作流程

1. 运行程序
2. 查看工具列表，输入序号选择工具（如输入"1"选择第一个工具）
3. 查看目录列表，输入序号选择目录或输入新路径
4. 查看命令历史，输入新命令或按回车使用默认命令
5. 确认执行命令

## 默认工具

首次运行时，程序会自动添加以下示例工具：

- Python (python)
- Git (git)
- Dir (dir) - Windows目录列表命令
- Echo (echo) - 显示消息命令

## 添加新工具

可以通过直接编辑数据库或在程序中添加代码来添加新工具：

```python
db_manager.add_tool("工具名称", "工具路径", "工具描述", "版本号")
```

## 注意事项

1. 工具路径可以是完整路径或系统PATH中的命令
2. 目录路径必须存在或程序会询问是否创建
3. 命令将在指定目录中执行
4. 所有操作都会被记录到数据库中以便下次快速访问

## 数据库文件

程序会在同目录下创建 `tools.db` 文件存储所有数据。
如果需要重置数据，可以删除该文件，程序会自动重新创建。