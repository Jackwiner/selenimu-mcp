@echo off
REM Edge 调试模式启动脚本（保留扩展）
REM 使用方法：双击运行此脚本

echo 启动 Edge 调试模式...
start "" "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --remote-debugging-port=9222

echo Edge 已启动
echo.
echo 请等待几秒后运行 selenium 脚本连接
pause
