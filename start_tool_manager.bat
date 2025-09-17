@echo off
REM 常用工具管理器启动脚本

REM 设置当前目录为脚本所在目录
cd /d %~dp0

REM 检查Python是否可用
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到Python解释器
    echo 请确保Python已安装并添加到系统PATH中
    pause
    exit /b 1
)

REM 启动工具管理器
echo 启动常用工具管理器...
python run_tool_manager.py

REM 暂停以查看输出
pause