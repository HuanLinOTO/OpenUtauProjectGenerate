# OpenUtau 工程文件生成器

基于 Web 的 OpenUtau 项目文件 (.ustx) 生成器，使用 Google Gemini AI 自动为输入的歌词生成旋律和工程文件。

## 功能特点

- 🎵 **AI 旋律生成**: 使用 Google Gemini AI 自动为歌词生成符合风格的旋律
- 🎤 **多种演唱风格**: 支持快速活泼、慢速抒情、动感流行等多种预设风格
- 📝 **自定义风格**: 支持用户自定义演唱风格描述
- 💾 **直接下载**: 生成的 .ustx 文件可直接在 OpenUtau 中打开使用
- 🔍 **实时预览**: 支持预览生成的 YAML 内容
- 📱 **响应式设计**: 支持手机和桌面端访问

## 技术栈

- **后端**: Python Flask
- **AI**: Google Gemini AI
- **前端**: HTML5 + CSS3 + JavaScript
- **数据格式**: YAML (OpenUtau .ustx 格式)

## 安装与运行

### 1. 环境要求

- Python 3.8 或更高版本
- Google Gemini AI API 密钥

### 2. 安装依赖

```bash
# 克隆或下载项目
cd OpenUtauProjectGenerate

# 安装依赖
uv sync
# 或者使用 pip
pip install flask google-genai pyyaml python-dotenv
```

### 3. 配置 API 密钥

复制环境变量模板并配置：

```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

编辑 `.env` 文件，添加你的 Gemini API 密钥和配置：

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
GEMINI_BASE_URL=https://generativelanguage.googleapis.com
FLASK_ENV=development
FLASK_DEBUG=True
```

### 4. 运行应用

```bash
python app.py
```

应用将启动在以下地址：

- **本地访问**: `http://localhost:5000`
- **局域网访问**: `http://[你的IP地址]:5000` (可从手机、其他设备访问)

### 📱 移动端访问

配置为监听 `0.0.0.0`，支持从局域网的其他设备访问：

1. 在同一 WiFi 网络下的设备都可以访问
2. 找到你的电脑 IP 地址（如：192.168.1.100）
3. 在其他设备浏览器中输入：`http://192.168.1.100:5000`

## 使用方法

1. **输入歌词**: 在文本框中输入要演唱的歌词
2. **选择风格**: 从预设风格中选择，或使用自定义风格描述
3. **生成工程**: 点击"生成工程文件"按钮，AI 将自动生成旋律
4. **预览下载**: 可以预览 YAML 内容或直接下载 .ustx 文件
5. **导入 OpenUtau**: 将下载的 .ustx 文件导入 OpenUtau 即可使用

## API 接口

### POST /generate

生成 OpenUtau 工程文件

**请求体**:

```json
{
  "project_name": "项目名称",
  "lyrics": "要演唱的歌词",
  "style": "演唱风格描述"
}
```

**响应**:

```json
{
  "success": true,
  "project": {
    /* USTX 项目对象 */
  },
  "yaml_content": "YAML 格式内容"
}
```

### POST /download

下载 .ustx 文件

**请求体**:

```json
{
  "yaml_content": "YAML 内容",
  "filename": "文件名.ustx"
}
```

## 项目结构

```
OpenUtauProjectGenerate/
├── app.py                 # Flask 主应用
├── pyproject.toml        # 项目配置
├── .env.example          # 环境变量模板
├── README.md             # 项目说明
├── templates/
│   └── index.html        # 主页面模板
└── static/
    ├── css/
    │   └── style.css     # 样式文件
    └── js/
        └── main.js       # 前端脚本
```

## 示例输入

**歌词**:

```
什么声响 回头却是空荡
夜色茫茫 叫人心慌慌
闭眼睁眼 我已端坐轿上
见繁华街巷
```

**风格**: 快速演唱，节奏明快，情绪轻松愉快，活泼可爱，变化丰富

生成的 .ustx 文件将包含：

- 适合风格的 BPM 设置
- 为每个字符生成的音符和音高
- 标准的 OpenUtau 项目结构
- DiffSinger 中文语音合成器配置

## 获取 Gemini API 密钥

1. 访问 [Google AI Studio](https://aistudio.google.com/)
2. 登录 Google 账号
3. 创建新的 API 密钥
4. 将密钥添加到 `.env` 文件中

## 注意事项

- 确保已安装 OpenUtau 软件来打开生成的文件
- API 密钥请妥善保管，不要泄露给他人
- 生成的旋律质量取决于输入的歌词和风格描述
- 建议使用具体、详细的风格描述来获得更好的效果

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 相关链接

- [OpenUtau](https://github.com/stakira/OpenUtau) - 开源歌声合成软件
- [Google Gemini AI](https://ai.google.dev/) - Google AI 平台
- [USTX 格式文档](https://github.com/stakira/OpenUtau/wiki) - OpenUtau 项目格式说明
