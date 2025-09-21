from flask import Flask, render_template, request, jsonify, send_file
import os
import yaml
import tempfile
import json
from datetime import datetime
from dotenv import load_dotenv
from google import genai
import re
import random

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Initialize Gemini client with configurable settings
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
GEMINI_BASE_URL = os.getenv("GEMINI_BASE_URL")

# Initialize client with custom base URL if provided
try:
    if GEMINI_BASE_URL:
        # Try to create client with custom base URL
        # Method 1: Using direct parameter (if supported)
        try:
            client = genai.Client(
                api_key=GEMINI_API_KEY,
                transport="rest",
                client_options={"api_endpoint": GEMINI_BASE_URL},
            )
            print(f"✅ 使用自定义API端点: {GEMINI_BASE_URL}")
        except Exception:
            # Method 2: Try http_options as dict
            try:
                client = genai.Client(
                    api_key=GEMINI_API_KEY, http_options={"base_url": GEMINI_BASE_URL}
                )
                print(f"✅ 使用http_options配置: {GEMINI_BASE_URL}")
            except Exception:
                # Method 3: Set environment variable as fallback
                os.environ["GOOGLE_AI_API_BASE"] = GEMINI_BASE_URL
                client = genai.Client(api_key=GEMINI_API_KEY)
                print(f"⚠️ 通过环境变量设置端点: {GEMINI_BASE_URL}")
    else:
        client = genai.Client(api_key=GEMINI_API_KEY)
        print("✅ 使用默认官方API端点")
except Exception as e:
    # Ultimate fallback
    print(f"⚠️ 客户端初始化失败，使用默认配置: {e}")
    client = genai.Client(api_key=GEMINI_API_KEY)


def validate_gemini_config():
    """验证Gemini配置是否正确"""
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
        raise ValueError("请在 .env 文件中设置有效的 GEMINI_API_KEY")

    print("✅ Gemini 配置:")
    print(f"   模型: {GEMINI_MODEL}")
    print(f"   API基础URL: {GEMINI_BASE_URL if GEMINI_BASE_URL else '默认官方API'}")
    print(
        f"   API密钥: {'已设置 (***' + GEMINI_API_KEY[-4:] + ')' if GEMINI_API_KEY else '未设置'}"
    )


# 验证配置
try:
    validate_gemini_config()
except ValueError as e:
    print(f"⚠️  配置警告: {e}")
    print("   应用将启动，但AI功能可能无法正常工作")

# Default USTX template based on the provided example
USTX_TEMPLATE = {
    "name": "AI Generated Project",
    "comment": "",
    "output_dir": "Vocal",
    "cache_dir": "UCache",
    "ustx_version": "0.7",
    "resolution": 480,
    "bpm": 120,
    "beat_per_bar": 4,
    "beat_unit": 4,
    "expressions": {
        "dyn": {
            "name": "dynamics (curve)",
            "abbr": "dyn",
            "type": "Curve",
            "min": -240,
            "max": 120,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "pitd": {
            "name": "pitch deviation (curve)",
            "abbr": "pitd",
            "type": "Curve",
            "min": -1200,
            "max": 1200,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "clr": {
            "name": "voice color",
            "abbr": "clr",
            "type": "Options",
            "min": 0,
            "max": -1,
            "default_value": 0,
            "is_flag": False,
            "options": [],
        },
        "eng": {
            "name": "resampler engine",
            "abbr": "eng",
            "type": "Options",
            "min": 0,
            "max": 1,
            "default_value": 0,
            "is_flag": False,
            "options": ["", "worldline"],
        },
        "vel": {
            "name": "velocity",
            "abbr": "vel",
            "type": "Numerical",
            "min": 0,
            "max": 200,
            "default_value": 100,
            "is_flag": False,
            "flag": "",
        },
        "vol": {
            "name": "volume",
            "abbr": "vol",
            "type": "Numerical",
            "min": 0,
            "max": 200,
            "default_value": 100,
            "is_flag": False,
            "flag": "",
        },
        "atk": {
            "name": "attack",
            "abbr": "atk",
            "type": "Numerical",
            "min": 0,
            "max": 200,
            "default_value": 100,
            "is_flag": False,
            "flag": "",
        },
        "dec": {
            "name": "decay",
            "abbr": "dec",
            "type": "Numerical",
            "min": 0,
            "max": 100,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "gen": {
            "name": "gender",
            "abbr": "gen",
            "type": "Numerical",
            "min": -100,
            "max": 100,
            "default_value": 0,
            "is_flag": True,
            "flag": "g",
        },
        "genc": {
            "name": "gender (curve)",
            "abbr": "genc",
            "type": "Curve",
            "min": -100,
            "max": 100,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "bre": {
            "name": "breath",
            "abbr": "bre",
            "type": "Numerical",
            "min": 0,
            "max": 100,
            "default_value": 0,
            "is_flag": True,
            "flag": "B",
        },
        "brec": {
            "name": "breathiness (curve)",
            "abbr": "brec",
            "type": "Curve",
            "min": -100,
            "max": 100,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "lpf": {
            "name": "lowpass",
            "abbr": "lpf",
            "type": "Numerical",
            "min": 0,
            "max": 100,
            "default_value": 0,
            "is_flag": True,
            "flag": "H",
        },
        "norm": {
            "name": "normalize",
            "abbr": "norm",
            "type": "Numerical",
            "min": 0,
            "max": 100,
            "default_value": 86,
            "is_flag": True,
            "flag": "P",
        },
        "mod": {
            "name": "modulation",
            "abbr": "mod",
            "type": "Numerical",
            "min": 0,
            "max": 100,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "mod+": {
            "name": "modulation plus",
            "abbr": "mod+",
            "type": "Numerical",
            "min": 0,
            "max": 100,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "alt": {
            "name": "alternate",
            "abbr": "alt",
            "type": "Numerical",
            "min": 0,
            "max": 16,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "dir": {
            "name": "direct",
            "abbr": "dir",
            "type": "Options",
            "min": 0,
            "max": 1,
            "default_value": 0,
            "is_flag": False,
            "options": ["off", "on"],
        },
        "shft": {
            "name": "tone shift",
            "abbr": "shft",
            "type": "Numerical",
            "min": -36,
            "max": 36,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "shfc": {
            "name": "tone shift (curve)",
            "abbr": "shfc",
            "type": "Curve",
            "min": -1200,
            "max": 1200,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "tenc": {
            "name": "tension (curve)",
            "abbr": "tenc",
            "type": "Curve",
            "min": -100,
            "max": 100,
            "default_value": 0,
            "is_flag": False,
            "flag": "",
        },
        "voic": {
            "name": "voicing (curve)",
            "abbr": "voic",
            "type": "Curve",
            "min": 0,
            "max": 100,
            "default_value": 100,
            "is_flag": False,
            "flag": "",
        },
    },
    "exp_selectors": [
        "dyn",
        "pitd",
        "clr",
        "alt",
        "vel",
        "vol",
        "atk",
        "dec",
        "gen",
        "bre",
    ],
    "exp_primary": 0,
    "exp_secondary": 1,
    "key": 0,
    "time_signatures": [{"bar_position": 0, "beat_per_bar": 4, "beat_unit": 4}],
    "tempos": [{"position": 0, "bpm": 120}],
    "tracks": [
        {
            "singer": "yousaV1.61",
            "phonemizer": "OpenUtau.Core.DiffSinger.DiffSingerChinesePhonemizer",
            "renderer_settings": {"renderer": "DIFFSINGER"},
            "track_name": "Track1",
            "track_color": "Blue",
            "mute": False,
            "solo": False,
            "volume": 0,
            "pan": 0,
            "track_expressions": [],
            "voice_color_names": [
                "01:Bright",
                "02:Cute",
                "03:Normal",
                "04:Whisper",
                "05:Classic",
            ],
        }
    ],
    "voice_parts": [],
    "wave_parts": [],
}


def generate_melody_with_ai(lyrics, style):
    """使用Gemini AI生成旋律信息"""

    prompt = f"""
    你是一个专业的音乐制作人和旋律生成专家。现在需要为以下歌词创作旋律：

    歌词：
    {lyrics}

    风格要求：{style}

    请按照以下要求生成旋律信息：

    1. 为每个字符（包括标点符号）分配一个音符
    2. 音高范围：48-72 (对应C3-C5)
    3. 每个音符时长：240-960 ticks (对应八分音符到全音符)
    4. 根据风格调整节奏和音高变化
    5. 标点符号可以用休止符或延长音处理

    请返回JSON格式的数据，包含每个字符的信息：
    {{
        "characters": [
            {{
                "char": "字符",
                "tone": 音高值(48-72),
                "duration": 时长(240-960),
                "is_rest": false
            }}
        ],
        "total_duration": 总时长,
        "bpm": 建议BPM值
    }}

    注意：
    - 快速演唱风格适合120-140 BPM
    - 音高变化要丰富但不突兀
    - 节奏要符合中文的语调和韵律
    - 每个字符都必须有对应的音符信息
    """

    try:
        response = client.models.generate_content(model=GEMINI_MODEL, contents=prompt)

        # 提取JSON部分
        response_text = response.text.strip()
        json_start = response_text.find("{")
        json_end = response_text.rfind("}") + 1

        if json_start != -1 and json_end != -1:
            json_text = response_text[json_start:json_end]
            return json.loads(json_text)
        else:
            raise ValueError("No valid JSON found in response")

    except Exception as e:
        print(f"AI generation error: {e}")
        # 返回默认的简单旋律
        return generate_simple_melody(lyrics)


def generate_simple_melody(lyrics):
    """生成简单的默认旋律"""
    characters = []
    position = 0

    base_tones = [60, 62, 64, 65, 67, 69, 71]  # C大调音阶

    for char in lyrics:
        if char.isspace():
            continue

        # 简单的音高分配
        tone = random.choice(base_tones)
        duration = 480 if char in "，。！？" else 240

        characters.append(
            {"char": char, "tone": tone, "duration": duration, "is_rest": False}
        )
        position += duration

    return {"characters": characters, "total_duration": position, "bpm": 120}


def create_ustx_project(lyrics, style, project_name="AI Generated Song"):
    """创建完整的USTX项目"""

    # 生成旋律
    melody_data = generate_melody_with_ai(lyrics, style)

    # 创建项目副本
    project = USTX_TEMPLATE.copy()
    project["name"] = project_name
    project["bpm"] = melody_data.get("bpm", 120)
    project["tempos"][0]["bpm"] = melody_data.get("bpm", 120)

    # 创建音符
    notes = []
    position = 480  # 起始位置（留一些空白）

    for char_data in melody_data["characters"]:
        if char_data["char"].isspace() or char_data.get("is_rest", False):
            position += char_data["duration"]
            continue

        note = {
            "position": position,
            "duration": char_data["duration"],
            "tone": char_data["tone"],
            "lyric": char_data["char"],
            "pitch": {
                "data": [
                    {"x": -40, "y": 0, "shape": "io"},
                    {"x": 40, "y": 0, "shape": "io"},
                ],
                "snap_first": True,
            },
            "vibrato": {
                "length": 0,
                "period": 175,
                "depth": 25,
                "in": 10,
                "out": 10,
                "shift": 0,
                "drift": 0,
                "vol_link": 0,
            },
            "phoneme_expressions": [],
            "phoneme_overrides": [],
        }

        notes.append(note)
        position += char_data["duration"]

    # 创建声部
    voice_part = {
        "duration": position + 480,  # 结尾留些空白
        "name": "Generated Part",
        "comment": f"Generated with style: {style}",
        "track_no": 0,
        "position": 0,
        "notes": notes,
        "curves": [],
    }

    project["voice_parts"] = [voice_part]

    return project


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate_project():
    try:
        data = request.get_json()
        lyrics = data.get("lyrics", "").strip()
        style = data.get("style", "").strip()
        project_name = data.get("project_name", "AI Generated Song").strip()

        if not lyrics:
            return jsonify({"error": "请输入歌词"}), 400

        if not style:
            style = "常规演唱"

        # 生成USTX项目
        project = create_ustx_project(lyrics, style, project_name)

        # 转换为YAML格式
        yaml_content = yaml.dump(
            project, allow_unicode=True, default_flow_style=False, sort_keys=False
        )

        return jsonify(
            {"success": True, "project": project, "yaml_content": yaml_content}
        )

    except Exception as e:
        return jsonify({"error": f"生成失败: {str(e)}"}), 500


@app.route("/download", methods=["POST"])
def download_project():
    try:
        data = request.get_json()
        yaml_content = data.get("yaml_content", "")
        filename = data.get("filename", "generated_project.ustx")

        if not yaml_content:
            return jsonify({"error": "没有可下载的内容"}), 400

        # 创建临时文件
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".ustx", delete=False, encoding="utf-8"
        ) as f:
            f.write(yaml_content)
            temp_path = f.name

        return send_file(temp_path, as_attachment=True, download_name=filename)

    except Exception as e:
        return jsonify({"error": f"下载失败: {str(e)}"}), 500


if __name__ == "__main__":
    # 从环境变量获取主机和端口配置
    host = os.getenv("FLASK_HOST", "0.0.0.0")
    port = int(os.getenv("FLASK_PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "True").lower() == "true"

    print(f"🚀 启动Flask应用:")
    print(f"   主机: {host}")
    print(f"   端口: {port}")
    print(f"   调试模式: {'开启' if debug else '关闭'}")
    print(f"   访问地址: http://{host}:{port}")
    if host == "0.0.0.0":
        print(f"   本地访问: http://localhost:{port}")
        print(f"   局域网访问: http://[你的IP地址]:{port}")
    print("-" * 50)

    app.run(host=host, port=port, debug=debug)
