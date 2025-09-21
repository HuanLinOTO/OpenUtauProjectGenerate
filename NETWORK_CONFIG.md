# Flask 网络配置说明

## 📡 网络配置选项

应用现在支持通过环境变量配置网络参数，让你可以灵活地控制 Flask 应用的网络行为。

### 🔧 环境变量配置

在 `.env` 文件中配置以下参数：

```env
# Flask网络配置
FLASK_HOST=0.0.0.0      # 监听地址
FLASK_PORT=5000         # 监听端口
FLASK_DEBUG=True        # 调试模式
```

### 📋 配置选项详解

| 配置项        | 默认值    | 说明           | 示例                   |
| ------------- | --------- | -------------- | ---------------------- |
| `FLASK_HOST`  | `0.0.0.0` | 监听的 IP 地址 | `127.0.0.1`, `0.0.0.0` |
| `FLASK_PORT`  | `5000`    | 监听的端口号   | `5000`, `8080`, `3000` |
| `FLASK_DEBUG` | `True`    | 调试模式开关   | `True`, `False`        |

### 🌐 不同监听地址的含义

#### 🏠 localhost/127.0.0.1 (仅本地)

```env
FLASK_HOST=127.0.0.1
```

- **特点**: 只能从本机访问
- **用途**: 开发测试，安全性最高
- **访问**: `http://localhost:5000`

#### 🌍 0.0.0.0 (所有接口)

```env
FLASK_HOST=0.0.0.0
```

- **特点**: 监听所有网络接口
- **用途**: 局域网访问，移动端测试
- **访问**:
  - 本地: `http://localhost:5000`
  - 局域网: `http://[IP地址]:5000`

#### 🔒 特定 IP 地址

```env
FLASK_HOST=192.168.1.100
```

- **特点**: 只监听指定网络接口
- **用途**: 限制特定网络访问
- **访问**: `http://192.168.1.100:5000`

### 📱 移动设备访问设置

#### 1. 配置监听所有接口

```env
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
```

#### 2. 查找电脑 IP 地址

**Windows**:

```bash
ipconfig | findstr "IPv4"
```

**Linux/Mac**:

```bash
ip addr show | grep inet
# 或者
ifconfig | grep inet
```

#### 3. 防火墙设置

**Windows 防火墙**:

```bash
# 允许Python程序通过防火墙
netsh advfirewall firewall add rule name="Flask App" dir=in action=allow protocol=TCP localport=5000
```

**Linux iptables**:

```bash
sudo iptables -A INPUT -p tcp --dport 5000 -j ACCEPT
```

### 🏗️ 不同场景的配置示例

#### 开发环境 (默认)

```env
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_DEBUG=True
```

#### 生产环境

```env
FLASK_HOST=127.0.0.1
FLASK_PORT=8080
FLASK_DEBUG=False
```

#### 演示环境

```env
FLASK_HOST=0.0.0.0
FLASK_PORT=80
FLASK_DEBUG=False
```

#### 多端口部署

```env
FLASK_HOST=0.0.0.0
FLASK_PORT=8001
FLASK_DEBUG=False
```

### 🔍 启动信息解读

应用启动时会显示详细的网络信息：

```bash
🚀 启动Flask应用:
   主机: 0.0.0.0
   端口: 5000
   调试模式: 开启
   访问地址: http://0.0.0.0:5000
   本地访问: http://localhost:5000
   局域网访问: http://[你的IP地址]:5000
--------------------------------------------------
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.5.114:5000  ← 实际IP地址
```

### ⚠️ 安全注意事项

#### 1. 开发 vs 生产

- **开发**: 可以使用 `0.0.0.0` 方便测试
- **生产**: 建议使用 `127.0.0.1` 或反向代理

#### 2. 防火墙配置

```bash
# 只允许局域网访问
iptables -A INPUT -s 192.168.0.0/16 -p tcp --dport 5000 -j ACCEPT
iptables -A INPUT -p tcp --dport 5000 -j DROP
```

#### 3. 反向代理设置 (Nginx)

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 🛠️ 常见问题排查

#### 问题 1: 无法从其他设备访问

**解决方案**:

1. 确认 `FLASK_HOST=0.0.0.0`
2. 检查防火墙设置
3. 确认设备在同一网络

#### 问题 2: 端口被占用

**解决方案**:

```bash
# 查看端口占用
netstat -ano | findstr :5000

# 更换端口
FLASK_PORT=8080
```

#### 问题 3: 权限不足

**解决方案**:

```bash
# Linux下使用非特权端口 (>1024)
FLASK_PORT=8080

# 或使用sudo (不推荐开发环境)
sudo python app.py
```

### 🔧 高级配置

#### 1. 多进程部署

```python
if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        threaded=True,  # 多线程
        processes=1     # 进程数
    )
```

#### 2. SSL 配置

```python
app.run(
    host='0.0.0.0',
    port=443,
    ssl_context='adhoc'  # 自签名证书
)
```

#### 3. 性能监控

```python
from werkzeug.middleware.profiler import ProfilerMiddleware
app.wsgi_app = ProfilerMiddleware(app.wsgi_app)
```

---

**总结**: 通过配置 `FLASK_HOST=0.0.0.0`，你的 OpenUtau 工程文件生成器现在可以从局域网的任何设备访问，包括手机、平板等移动设备！
