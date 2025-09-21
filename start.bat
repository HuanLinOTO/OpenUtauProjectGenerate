@echo off
echo ==================================
echo OpenUtau 工程文件生成器
echo ==================================
echo.

echo 检查依赖...
if not exist ".venv" (
    echo 安装依赖中...
    uv sync
    if errorlevel 1 (
        echo 依赖安装失败！请检查 Python 环境。
        pause
        exit /b 1
    )
)

echo 检查配置...
if not exist ".env" (
    echo 创建配置文件...
    copy ".env.example" ".env"
    echo.
    echo 请编辑 .env 文件并添加您的 Gemini API 密钥！
    echo 配置项目：
    echo   - GEMINI_API_KEY: 您的Gemini API密钥
    echo   - GEMINI_MODEL: AI模型名称（默认：gemini-2.5-flash）
    echo   - GEMINI_BASE_URL: API基础URL（默认官方地址）
    echo.
    echo 然后重新运行此脚本。
    pause
    exit /b 1
)

echo.
echo 启动应用...
echo 应用将在以下地址运行:
echo   - 本地访问: http://localhost:5000
echo   - 局域网访问: http://[你的IP地址]:5000
echo 按 Ctrl+C 停止服务
echo.

python app.py
