@echo off
echo ========================================
echo    MCP连接问题快速修复脚本
echo ========================================
echo.

echo [1/4] 检查Python环境...
python --version
if errorlevel 1 (
    echo 错误: 未找到Python
    pause
    exit /b 1
)

echo.
echo [2/4] 安装MCP依赖...
cd /d "%~dp0mcp_server"
uv pip install mcp requests
if errorlevel 1 (
    echo 错误: 安装依赖失败
    pause
    exit /b 1
)

echo.
echo [3/4] 测试MCP服务器...
python server.py
echo 注意: 如果看到JSON错误，这是正常的

echo.
echo [4/4] 配置信息...
echo.
echo 请将以下配置添加到Trae的MCP设置中：
echo.
echo ========================================
echo "my-notes": {
echo   "command": "E:\\py\\study\\pythonProject\\.venv\\Scripts\\python.exe",
echo   "args": [
echo     "E:\\py\\study\\pythonProject\\my-notes-system\\mcp_server\\server.py"
echo   ],
echo   "env": {}
echo }
echo ========================================
echo.
echo 配置文件位置：
echo C:\Users\贾依翔\AppData\Roaming\Trae CN\User\mcp.json
echo.

echo ========================================
echo    修复完成！
echo ========================================
echo.
echo 接下来请：
echo 1. 更新MCP配置文件
echo 2. 重启Trae应用
echo 3. 测试笔记功能
echo.
pause
