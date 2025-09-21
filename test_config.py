#!/usr/bin/env python3
"""
配置测试脚本 - 验证 Gemini AI 配置
"""

import os
import sys
from dotenv import load_dotenv


def test_configuration():
    """测试配置文件"""
    print("🔧 Gemini AI 配置测试")
    print("=" * 50)

    # 加载环境变量
    load_dotenv()

    # 读取配置
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    base_url = os.getenv("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com")

    print("📋 当前配置:")
    print(
        f"   API Key: {'✅ 已设置' if api_key and api_key != 'your_gemini_api_key_here' else '❌ 未设置或使用默认值'}"
    )
    print(f"   模型: {model}")
    print(f"   基础URL: {base_url}")

    # 验证配置
    issues = []

    if not api_key:
        issues.append("GEMINI_API_KEY 未设置")
    elif api_key == "your_gemini_api_key_here":
        issues.append("GEMINI_API_KEY 仍为默认值，请设置真实的API密钥")

    if not model:
        issues.append("GEMINI_MODEL 未设置")

    if not base_url:
        issues.append("GEMINI_BASE_URL 未设置")

    print("\n🔍 配置检查:")
    if issues:
        print("   发现以下问题:")
        for issue in issues:
            print(f"   ❌ {issue}")
        print("\n💡 解决方案:")
        print("   1. 检查 .env 文件是否存在")
        print("   2. 确保所有必需的环境变量都已正确设置")
        print("   3. 从 Google AI Studio 获取有效的 API 密钥")
        return False
    else:
        print("   ✅ 所有配置项都已正确设置")
        return True


def test_model_variants():
    """测试不同模型配置"""
    print("\n🎯 支持的模型变体:")

    models = [
        "gemini-2.5-flash",
        "gemini-1.5-pro",
        "gemini-1.5-flash",
        "gemini-1.0-pro",
    ]

    current_model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    for model in models:
        status = "✅ 当前使用" if model == current_model else "⚪ 可选"
        print(f"   {status} {model}")

    print(f"\n💡 要更换模型，请在 .env 文件中设置: GEMINI_MODEL={current_model}")


def test_base_url_options():
    """测试不同的基础URL配置"""
    print("\n🌐 支持的API端点:")

    urls = [
        ("官方API", "https://generativelanguage.googleapis.com"),
        ("自定义代理", "https://your-proxy.example.com"),
        ("本地代理", "http://localhost:8080"),
    ]

    current_url = os.getenv(
        "GEMINI_BASE_URL", "https://generativelanguage.googleapis.com"
    )

    for name, url in urls:
        status = "✅ 当前使用" if url == current_url else "⚪ 可选"
        print(f"   {status} {name}: {url}")

    print(f"\n💡 要更换API端点，请在 .env 文件中设置: GEMINI_BASE_URL={current_url}")


def show_env_template():
    """显示完整的环境变量模板"""
    print("\n📝 完整的 .env 配置模板:")
    print("-" * 40)
    print("""# Gemini AI 配置
GEMINI_API_KEY=your_actual_api_key_here
GEMINI_MODEL=gemini-2.5-flash
GEMINI_BASE_URL=https://generativelanguage.googleapis.com

# Flask 应用配置
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000""")
    print("-" * 40)


def main():
    """主函数"""
    success = test_configuration()

    if success:
        test_model_variants()
        test_base_url_options()

        print("\n🎉 配置测试完成！")
        print("   应用应该可以正常使用 AI 功能")
    else:
        print("\n⚠️  配置存在问题，请修复后重试")

    show_env_template()

    return success


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n💥 测试过程中出现错误: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)
