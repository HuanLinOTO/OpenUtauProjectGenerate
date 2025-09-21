#!/usr/bin/env python3
"""
测试 OpenUtau 工程文件生成器的核心功能
"""

import json
import yaml
from app import generate_simple_melody, create_ustx_project, USTX_TEMPLATE


def test_simple_melody_generation():
    """测试简单旋律生成功能"""
    print("🎵 测试简单旋律生成...")

    test_lyrics = "什么声响 回头却是空荡"
    melody = generate_simple_melody(test_lyrics)

    print(f"   输入歌词: {test_lyrics}")
    print(f"   生成字符数: {len(melody['characters'])}")
    print(f"   总时长: {melody['total_duration']} ticks")
    print(f"   BPM: {melody['bpm']}")

    # 验证每个字符都有音符
    lyrics_chars = [c for c in test_lyrics if not c.isspace()]
    print(f"   歌词字符数: {len(lyrics_chars)}")
    print(f"   生成的音符字符: {[c['char'] for c in melody['characters']]}")

    assert len(melody["characters"]) == len(lyrics_chars), "音符数量与字符数量不匹配"
    print("   ✅ 简单旋律生成测试通过！")
    return melody


def test_ustx_project_creation():
    """测试完整USTX项目创建"""
    print("\n📁 测试USTX项目创建...")

    test_lyrics = "什么声响 回头却是空荡\n夜色茫茫 叫人心慌慌"
    test_style = "快速演唱，节奏明快"
    project_name = "测试项目"

    project = create_ustx_project(test_lyrics, test_style, project_name)

    print(f"   项目名称: {project['name']}")
    print(f"   USTX版本: {project['ustx_version']}")
    print(f"   轨道数: {len(project['tracks'])}")
    print(f"   声部数: {len(project['voice_parts'])}")

    if project["voice_parts"]:
        voice_part = project["voice_parts"][0]
        print(f"   音符数: {len(voice_part['notes'])}")
        print(f"   声部时长: {voice_part['duration']} ticks")

        # 显示前几个音符
        for i, note in enumerate(voice_part["notes"][:5]):
            print(
                f"     音符{i + 1}: '{note['lyric']}' - 音高{note['tone']} - 时长{note['duration']}"
            )

    # 验证项目结构
    required_keys = ["name", "ustx_version", "tracks", "voice_parts", "expressions"]
    for key in required_keys:
        assert key in project, f"缺少必需的项目属性: {key}"

    print("   ✅ USTX项目创建测试通过！")
    return project


def test_yaml_export():
    """测试YAML导出功能"""
    print("\n📄 测试YAML导出...")

    # 创建一个简单的项目
    test_lyrics = "测试歌词"
    project = create_ustx_project(test_lyrics, "测试风格", "YAML测试")

    # 转换为YAML
    try:
        yaml_content = yaml.dump(
            project, allow_unicode=True, default_flow_style=False, sort_keys=False
        )
        print(f"   YAML内容长度: {len(yaml_content)} 字符")

        # 验证可以重新解析
        parsed_project = yaml.safe_load(yaml_content)
        assert parsed_project["name"] == project["name"], "YAML解析失败"

        print("   ✅ YAML导出测试通过！")
        return yaml_content

    except Exception as e:
        print(f"   ❌ YAML导出失败: {e}")
        raise


def test_template_validation():
    """验证USTX模板结构"""
    print("\n🔍 验证USTX模板结构...")

    template = USTX_TEMPLATE

    # 检查必需的字段
    required_fields = [
        "ustx_version",
        "resolution",
        "expressions",
        "tracks",
        "tempos",
        "time_signatures",
        "voice_parts",
        "wave_parts",
    ]

    for field in required_fields:
        assert field in template, f"模板缺少必需字段: {field}"
        print(f"   ✅ {field}")

    # 检查轨道配置
    assert len(template["tracks"]) > 0, "必须至少有一个轨道"
    track = template["tracks"][0]

    track_fields = ["singer", "phonemizer", "renderer_settings", "track_name"]
    for field in track_fields:
        assert field in track, f"轨道缺少必需字段: {field}"
        print(f"   ✅ 轨道.{field}")

    print("   ✅ USTX模板结构验证通过！")


def main():
    """运行所有测试"""
    print("🧪 OpenUtau 工程文件生成器 - 功能测试")
    print("=" * 50)

    try:
        # 运行各项测试
        test_template_validation()
        melody = test_simple_melody_generation()
        project = test_ustx_project_creation()
        yaml_content = test_yaml_export()

        print("\n" + "=" * 50)
        print("🎉 所有测试通过！")
        print("\n📋 测试总结:")
        print("  - ✅ 模板结构验证")
        print("  - ✅ 旋律生成功能")
        print("  - ✅ USTX项目创建")
        print("  - ✅ YAML格式导出")

        print(f"\n💾 测试生成的YAML内容预览（前200字符）:")
        print("-" * 40)
        print(yaml_content[:200] + "..." if len(yaml_content) > 200 else yaml_content)
        print("-" * 40)

        return True

    except AssertionError as e:
        print(f"\n❌ 测试失败: {e}")
        return False
    except Exception as e:
        print(f"\n💥 测试过程中出现错误: {e}")
        import traceback

        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
