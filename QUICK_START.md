# ⚡ 快速开始 - 3 步部署，获取链接

## 🎯 目标：5 分钟内获得可访问的 API 链接

---

## 步骤 1️⃣：推送代码到 GitHub

### 如果你还没有 GitHub 仓库：

1. **点击创建新仓库**：https://github.com/new
   - Repository name: `my-ai-mate`
   - 选择 Public（免费部署需要）
   - **不要**勾选 "Initialize with README"
   - 点击 "Create repository"

2. **在终端运行**（复制粘贴）：
```bash
cd /Users/dikuang/Work/Cursor_LF/AI_Project/my_ai_mate
git branch -M main
git remote add origin https://github.com/你的用户名/my-ai-mate.git
git push -u origin main
```
（将 `你的用户名` 替换为你的 GitHub 用户名）

### 如果已有 GitHub 仓库：
```bash
cd /Users/dikuang/Work/Cursor_LF/AI_Project/my_ai_mate
git remote add origin https://github.com/你的用户名/my-ai-mate.git
git branch -M main
git push -u origin main
```

---

## 步骤 2️⃣：部署到 Render（推荐，免费）

### 👉 **直接点击这个链接开始部署**：
**https://dashboard.render.com/new**

### 详细步骤：

1. **登录/注册 Render**
   - 如果没有账户，点击链接注册（支持 GitHub 登录）

2. **创建 Web Service**
   - 点击 "New" → "Web Service"
   - 如果提示连接 GitHub，点击 "Connect GitHub" 并授权

3. **选择仓库**
   - 在仓库列表中找到 `my-ai-mate`
   - 点击 "Connect"

4. **配置服务**（大部分已自动填充）
   - **Name**: `my-ai-mate-api`（或任意名称）
   - **Region**: 选择 `Singapore` 或 `Frankfurt`（离中国较近）
   - **Branch**: `main`
   - **Root Directory**: 留空
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

5. **点击 "Create Web Service"**

6. **等待部署**（约 2-3 分钟）
   - 可以看到构建日志
   - 部署成功后状态会显示 "Live"

7. **获取链接** 🎉
   - 部署完成后，在服务页面顶部会显示你的链接
   - 格式类似：`https://my-ai-mate-api.onrender.com`

---

## 步骤 3️⃣：测试你的 API

部署完成后，点击或访问以下链接：

### ✅ 健康检查端点
```
https://你的域名.onrender.com/health
```
应该返回：
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00",
  "service": "my_ai_mate"
}
```

### 📚 API 文档（Swagger UI）
```
https://你的域名.onrender.com/docs
```
**这个链接可以直接点击，查看完整的 API 文档和测试界面！**

### 📖 ReDoc 文档
```
https://你的域名.onrender.com/redoc
```

---

## 🎁 备选方案：Railway 部署

如果 Render 不可用，可以使用 Railway：

### 👉 **直接点击这个链接**：
**https://railway.app/new**

1. 点击 "Start a New Project"
2. 选择 "Deploy from GitHub repo"
3. 授权并选择 `my-ai-mate` 仓库
4. Railway 会自动检测配置并部署
5. 部署完成后，在服务设置 → "Settings" → "Generate Domain" 获取公网链接

---

## 💡 提示

- **首次访问可能较慢**：Render 免费版在无活动时会休眠，首次访问需要几秒唤醒
- **自动部署**：每次 push 代码到 GitHub，Render 会自动重新部署
- **查看日志**：在 Render 控制台的 "Logs" 标签页查看实时日志
- **自定义域名**：可以在 Render 设置中添加自己的域名

---

## 🆘 遇到问题？

1. **部署失败**：检查 "Logs" 标签页的错误信息
2. **无法访问**：确认服务状态是 "Live"
3. **需要帮助**：查看 `DEPLOY.md` 获取更详细的说明

---

## ✨ 完成！

现在你有了一个可以随时访问的 API 服务！🎉

