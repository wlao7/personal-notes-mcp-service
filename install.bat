@echo off
echo ========================================
echo    笔记系统快速启动脚本
echo ========================================
echo.

echo [1/3] 检查Python环境...
python --version
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python
    pause
    exit /b 1
)

echo.
echo [2/3] 安装笔记应用依赖...
cd /d "%~dp0notes_app"
pip install -r requirements.txt
if errorlevel 1 (
    echo 错误: 安装笔记应用依赖失败
    pause
    exit /b 1
)

echo.
echo [3/3] 安装MCP服务器依赖...
cd /d "%~dp0mcp_server"
pip install -r requirements.txt
if errorlevel 1 (
    echo 错误: 安装MCP服务器依赖失败
    pause
    exit /b 1
)

echo.
echo ========================================
echo    安装完成！
echo ========================================
echo.
echo 接下来请按以下步骤操作：
echo.
echo 1. 启动笔记应用：
echo    cd notes_app
echo    python app.py
echo.
echo 2. 配置MCP服务器：
echo    将 config/mcp_config.json 中的内容
echo    添加到您的AI应用配置中
echo.
echo 3. 重启AI应用即可使用
echo.
pause
