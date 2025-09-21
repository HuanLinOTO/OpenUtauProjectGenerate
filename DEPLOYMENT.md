# 部署指南

## 快速开始

### 1. 获取 Gemini API 密钥

1. 访问 [Google AI Studio](https://aistudio.google.com/)
2. 登录 Google 账号
3. 点击 "Get API Key"
4. 创建新的 API 密钥并复制

### 2. 配置环境

1. 复制环境配置文件：

   ```bash
   copy .env.example .env
   ```

2. 编辑 `.env` 文件，填入您的配置：
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   GEMINI_MODEL=gemini-2.5-flash
   GEMINI_BASE_URL=https://generativelanguage.googleapis.com
   FLASK_ENV=development
   FLASK_DEBUG=True
   ```

### 3. 安装运行

**方法一：使用启动脚本（推荐）**

```bash
# Windows
start.bat
```

**方法二：手动安装**

```bash
# 安装依赖
uv sync
# 或者使用 pip
pip install flask google-genai pyyaml python-dotenv

# 运行应用
python app.py
```

### 4. 访问应用

打开浏览器访问：`http://localhost:5000`

## 功能测试

运行测试脚本验证功能：

```bash
python test_functionality.py
```

## 生产部署

### 使用 Gunicorn（Linux/Mac）

1. 安装 Gunicorn：

   ```bash
   pip install gunicorn
   ```

2. 启动服务：
   ```bash
   gunicorn -w 4 -b 0.0.0.0:8000 app:app
   ```

### 使用 Docker

创建 `Dockerfile`：

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install uv && uv pip install -r pyproject.toml

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

构建和运行：

```bash
docker build -t openutau-generator .
docker run -p 5000:5000 --env-file .env openutau-generator
```

## 环境变量说明

| 变量名            | 说明                | 默认值                                      |
| ----------------- | ------------------- | ------------------------------------------- |
| `GEMINI_API_KEY`  | Gemini AI API 密钥  | _必需_                                      |
| `GEMINI_MODEL`    | 使用的 Gemini 模型  | `gemini-2.5-flash`                          |
| `GEMINI_BASE_URL` | Gemini API 基础 URL | `https://generativelanguage.googleapis.com` |
| `FLASK_ENV`       | Flask 运行环境      | `development`                               |
| `FLASK_DEBUG`     | 调试模式            | `True`                                      |
| `PORT`            | 服务端口            | `5000`                                      |

## 故障排除

### API 密钥问题

- 确保 API 密钥正确且有效
- 检查 `.env` 文件是否存在且格式正确

### 依赖安装失败

- 确保 Python 版本 >= 3.9
- 尝试更新 pip：`python -m pip install --upgrade pip`
- 使用虚拟环境避免冲突

### 生成失败

- 检查网络连接
- 验证 Gemini API 配额是否充足
- 查看应用日志了解详细错误

## 性能优化建议

1. **启用缓存**：为相同输入缓存结果
2. **请求限制**：添加频率限制防止滥用
3. **异步处理**：对于长时间的生成任务使用队列
4. **负载均衡**：生产环境使用多个实例

## 安全建议

1. **API 密钥安全**：

   - 不要在代码中硬编码 API 密钥
   - 使用环境变量或密钥管理服务
   - 定期轮换 API 密钥

2. **输入验证**：

   - 限制歌词长度
   - 过滤恶意内容
   - 验证文件上传

3. **生产部署**：
   - 使用 HTTPS
   - 设置防火墙规则
   - 启用日志记录和监控
