# 🚀 一键部署指南

## 最简单的方式：使用 Render（免费，推荐）

### 步骤 1：准备代码仓库

首先，将代码推送到 GitHub：

```bash
# 如果还没有初始化 git
git init
git add .
git commit -m "Initial commit: FastAPI health check service"

# 在 GitHub 创建新仓库，然后推送
git remote add origin https://github.com/你的用户名/my-ai-mate.git
git branch -M main
git push -u origin main
```

### 步骤 2：部署到 Render

**直接点击这个链接开始部署**：
👉 https://dashboard.render.com/new

1. 点击 "New" → "Web Service"
2. 连接你的 GitHub 账户（如果还没连接）
3. 选择你的 `my-ai-mate` 仓库
4. 配置如下：
   - **Name**: `my-ai-mate-api`（或任意名称）
   - **Region**: 选择离你最近的区域（如 Singapore）
   - **Branch**: `main`
   - **Root Directory**: 留空
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. 点击 "Create Web Service"
6. 等待 2-3 分钟部署完成
7. **部署完成后，你会得到一个公网链接，类似**：
   ```
   https://my-ai-mate-api.onrender.com
   ```

### 步骤 3：测试你的 API

部署完成后，访问：
- **健康检查**: https://你的域名.onrender.com/health
- **API 文档**: https://你的域名.onrender.com/docs

---

## 备选方案：Railway 部署（也很简单）

**直接点击这个链接开始部署**：
👉 https://railway.app/new

1. 点击 "Start a New Project"
2. 选择 "Deploy from GitHub repo"
3. 授权并选择你的仓库
4. Railway 会自动检测配置并部署
5. 部署完成后，在服务设置中获取公网域名

---

## 本地测试（部署前验证）

```bash
# 安装依赖
pip install -r requirements.txt

# 运行服务
uvicorn main:app --reload

# 访问
# http://localhost:8000/health
# http://localhost:8000/docs
```

---

## 常见问题

### Q: Render 部署后访问很慢？
A: Render 免费版在无活动时会休眠，首次访问需要几秒唤醒。可以考虑升级到付费版或使用 Railway。

### Q: 如何更新代码？
A: 只需 push 到 GitHub，Render/Railway 会自动重新部署。

### Q: 如何查看日志？
A: 在 Render/Railway 控制台的 "Logs" 标签页查看。

