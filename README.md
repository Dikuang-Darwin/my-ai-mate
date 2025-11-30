# My AI Mate API

FastAPI 项目 - AI助手服务

## 🚀 一键部署，获取可访问链接

### 📋 完整部署步骤（3 步完成）

#### 步骤 1️⃣：创建 GitHub 仓库并推送代码

👉 **点击创建新仓库**：https://github.com/new

1. Repository name: `my-ai-mate`
2. 选择 **Public**（免费部署需要）
3. **不要**勾选 "Initialize with README"
4. 点击 "Create repository"

**然后在终端运行以下命令：**

```bash
cd /Users/dikuang/Work/Cursor_LF/AI_Project/my_ai_mate
git init
git add .
git commit -m "Initial commit: FastAPI health check service"
git branch -M main
git remote add origin https://github.com/你的用户名/my-ai-mate.git
git push -u origin main
```

（将 `你的用户名` 替换为你的 GitHub 用户名）

---

#### 步骤 2️⃣：部署到 Render（推荐，免费）

👉 **直接点击这个链接开始部署**：https://dashboard.render.com/new

**操作步骤：**
1. 使用 GitHub 账号登录 Render
2. 点击 "New" → "Web Service"
3. 连接 GitHub 并选择 `my-ai-mate` 仓库
4. 配置（大部分会自动填充）：
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. 点击 "Create Web Service"
6. 等待 2-3 分钟部署完成
7. **获取你的链接** 🎉（类似：`https://my-ai-mate-api.onrender.com`）

---

#### 步骤 3️⃣：测试你的 API

部署完成后，访问：
- **健康检查**: `https://你的域名/health`
- **API 文档**: `https://你的域名/docs`
- **根路径**: `https://你的域名/`

---

### 🎯 备选方案：Railway 部署

👉 **直接点击这个链接开始部署**：https://railway.app/new

1. 使用 GitHub 账号登录
2. 选择 "Deploy from GitHub repo"
3. 选择你的仓库
4. Railway 会自动部署
5. 获取公网链接

---

### 📖 详细部署指南

查看 [DEPLOY.md](./DEPLOY.md) 获取更详细的部署说明和故障排除。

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

