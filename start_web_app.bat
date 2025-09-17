@echo off
REM 工具管理器Web界面启动脚本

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

REM 检查Flask是否已安装
python -c "import flask" >nul 2>&1
if %errorlevel% neq 0 (
    echo 正在安装Flask...
    pip install flask
    if %errorlevel% neq 0 (
        echo 错误: Flask安装失败
        pause
        exit /b 1
    )
)

REM 启动Web应用
echo 启动工具管理器Web界面...
echo 请在浏览器中访问 http://127.0.0.1:5000
python web_app.py

pause