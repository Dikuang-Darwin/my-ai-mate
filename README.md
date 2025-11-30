# My AI Mate API

FastAPI 项目 - AI助手服务

## 🚀 快速部署（一键部署，获取链接）

### 方式一：Render 部署（推荐，免费）

1. **点击此链接注册/登录 Render**：https://render.com
2. **点击此链接直接导入项目**：https://dashboard.render.com/new
3. 选择 "New Web Service"
4. 连接你的 GitHub 仓库（如果没有，先推送代码到 GitHub）
5. 使用以下配置：
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. 点击 "Create Web Service"
7. 等待部署完成（约 2-3 分钟）
8. 部署完成后，你会得到一个类似 `https://my-ai-mate-api.onrender.com` 的链接

### 方式二：Railway 部署（推荐，免费额度）

1. **点击此链接注册/登录 Railway**：https://railway.app
2. **点击此链接创建新项目**：https://railway.app/new
3. 选择 "Deploy from GitHub repo"
4. 选择你的仓库
5. Railway 会自动检测配置并部署
6. 部署完成后，点击服务获取公网链接

### 方式三：本地运行

```bash
# 安装依赖
pip install -r requirements.txt

# 运行服务
uvicorn main:app --reload
```

服务将在 http://localhost:8000 启动

## 📡 API 端点

部署后，你可以访问以下端点：

- `GET /` - 根路径，返回欢迎信息
- `GET /health` - 健康检查端点
- `GET /docs` - Swagger API 文档（自动生成）
- `GET /redoc` - ReDoc API 文档（自动生成）

## 🧪 测试

部署后访问：
- `https://你的域名/health` - 查看健康检查信息
- `https://你的域名/docs` - 查看 API 文档

## 📦 项目结构

```
my_ai_mate/
├── main.py              # FastAPI 主应用
├── requirements.txt     # Python 依赖
├── Procfile            # 部署启动命令
├── render.yaml         # Render 部署配置
├── railway.json        # Railway 部署配置
└── README.md           # 项目说明
```

