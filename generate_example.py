#!/usr/bin/env python3
"""
OpenUtau 工程文件生成器 - 示例生成脚本
演示如何为给定歌词生成完整的 .ustx 文件
"""

import os
import sys
from app import create_ustx_project
import yaml


def generate_example_project():
    """生成示例项目"""

    # 示例歌词（来自用户需求）
    lyrics = """什么声响 回头却是空荡
夜色茫茫 叫人心慌慌
闭眼睁眼 我已端坐轿上
见繁华街巷
我分不清 是幻梦
或身在局中
狐人倒酒 饮几盅
一身轻松
这天地轻 我为重
抬手是星空"""

    # 演唱风格
    style = "快速演唱，节奏明快，情绪轻松愉快，活泼可爱，变化丰富"

    # 项目名称
    project_name = "狐人倒酒 - AI生成版本"

    print("🎵 OpenUtau 工程文件生成器 - 示例生成")
    print("=" * 60)
    print(f"📝 歌词预览:")
    print(lyrics[:100] + "..." if len(lyrics) > 100 else lyrics)
    print(f"\n🎨 演唱风格: {style}")
    print(f"📁 项目名称: {project_name}")
    print("\n⚙️  开始生成...")

    # 生成项目
    try:
        project = create_ustx_project(lyrics, style, project_name)

        print("✅ 项目生成成功！")
        print(f"\n📊 项目统计:")
        print(f"   - USTX版本: {project['ustx_version']}")
        print(f"   - 分辨率: {project['resolution']} ticks")
        print(f"   - BPM: {project['bpm']}")
        print(f"   - 轨道数: {len(project['tracks'])}")

        if project["voice_parts"]:
            voice_part = project["voice_parts"][0]
            print(f"   - 音符数: {len(voice_part['notes'])}")
            print(f"   - 声部时长: {voice_part['duration']} ticks")

            # 计算预估时长
            duration_seconds = (
                voice_part["duration"] / project["resolution"] * 60 / project["bpm"]
            )
            duration_minutes = int(duration_seconds // 60)
            duration_secs = int(duration_seconds % 60)
            print(f"   - 预估时长: {duration_minutes}:{duration_secs:02d}")

        # 显示前几个音符作为示例
        print(f"\n🎼 前10个音符预览:")
        for i, note in enumerate(voice_part["notes"][:10]):
            tone_name = get_tone_name(note["tone"])
            print(
                f"   {i + 1:2d}. '{note['lyric']}' - {tone_name} - {note['duration']}t"
            )

        return project

    except Exception as e:
        print(f"❌ 生成失败: {e}")
        return None


def get_tone_name(tone_value):
    """将数字音高转换为音名"""
    note_names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    octave = (tone_value // 12) - 1
    note_index = tone_value % 12
    return f"{note_names[note_index]}{octave}"


def save_project_file(project, filename):
    """保存项目为 .ustx 文件"""
    try:
        yaml_content = yaml.dump(
            project, allow_unicode=True, default_flow_style=False, sort_keys=False
        )

        with open(filename, "w", encoding="utf-8") as f:
            f.write(yaml_content)

        file_size = os.path.getsize(filename)
        print(f"💾 文件已保存: {filename}")
        print(f"   文件大小: {file_size:,} 字节")
        print(f"   可以直接导入 OpenUtau 使用！")

        return True

    except Exception as e:
        print(f"❌ 保存失败: {e}")
        return False


def show_usage_instructions():
    """显示使用说明"""
    print("\n" + "=" * 60)
    print("📚 使用说明:")
    print("\n1. 📂 导入 OpenUtau:")
    print("   - 打开 OpenUtau 软件")
    print("   - 文件 → 打开项目")
    print("   - 选择生成的 .ustx 文件")

    print("\n2. 🔧 调整参数:")
    print("   - 检查歌手设置（默认: yousaV1.61）")
    print("   - 根据需要调整音高和时值")
    print("   - 添加表情参数和音素调整")

    print("\n3. 🎤 合成音频:")
    print("   - 点击播放预览")
    print("   - 渲染 → 导出音频")

    print("\n4. 💡 优化建议:")
    print("   - 手动调整不自然的音高转换")
    print("   - 为长音添加颤音效果")
    print("   - 调整呼吸音和咬字")


def main():
    """主函数"""

    # 生成示例项目
    project = generate_example_project()

    if not project:
        print("生成失败，退出程序")
        return 1

    # 保存文件
    filename = "generated_example.ustx"
    success = save_project_file(project, filename)

    if success:
        show_usage_instructions()

        print(f"\n🎉 示例生成完成！")
        print(f"📁 输出文件: {os.path.abspath(filename)}")

        # 询问是否打开文件位置
        try:
            response = input("\n是否打开文件所在文件夹? (y/n): ").strip().lower()
            if response in ["y", "yes", "是"]:
                if sys.platform == "win32":
                    os.system(f'explorer /select,"{os.path.abspath(filename)}"')
                elif sys.platform == "darwin":
                    os.system(f'open -R "{filename}"')
                else:
                    os.system(
                        f'xdg-open "{os.path.dirname(os.path.abspath(filename))}"'
                    )
        except KeyboardInterrupt:
            pass

    return 0 if success else 1


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n用户取消操作")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 程序出现错误: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)
