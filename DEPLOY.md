# 🚀 一键部署指南 - 获取可访问链接

## 🎯 最简单方式：使用 Render（免费，推荐）

### 步骤 1：推送代码到 GitHub

**如果还没有 GitHub 仓库，先创建：**

👉 **点击创建新仓库**：https://github.com/new

1. Repository name: `my-ai-mate`
2. 选择 **Public**（免费部署需要公开仓库）
3. **不要**勾选 "Initialize with README"
4. 点击 "Create repository"

**然后在终端运行：**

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

### 步骤 2：部署到 Render

👉 **直接点击这个链接开始部署**：https://dashboard.render.com/new

**详细步骤：**

1. **登录/注册 Render**
   - 如果没有账户，使用 GitHub 账号登录（推荐）

2. **创建 Web Service**
   - 点击 "New" → "Web Service"
   - 如果提示连接 GitHub，点击 "Connect GitHub" 并授权

3. **选择仓库**
   - 在仓库列表中找到 `my-ai-mate`
   - 点击 "Connect"

4. **配置服务**（大部分会自动填充）
   - **Name**: `my-ai-mate-api`（或任意名称）
   - **Region**: 选择 `Singapore` 或 `Frankfurt`（离中国较近）
   - **Branch**: `main`
   - **Root Directory**: 留空
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

5. **点击 "Create Web Service"**

6. **等待部署**（约 2-3 分钟）
   - 可以看到实时构建日志
   - 部署成功后状态会显示 "Live"

7. **获取链接** 🎉
   - 部署完成后，在服务页面顶部会显示你的链接
   - 类似：`https://my-ai-mate-api.onrender.com`

---

## 🎯 备选方案：Railway 部署（也很简单）

👉 **直接点击这个链接开始部署**：https://railway.app/new

1. 使用 GitHub 账号登录
2. 点击 "Start a New Project"
3. 选择 "Deploy from GitHub repo"
4. 选择你的 `my-ai-mate` 仓库
5. Railway 会自动检测配置并部署
6. 部署完成后，在服务设置中获取公网域名

---

## ✅ 部署完成后测试

部署成功后，你会得到一个类似这样的链接：
```
https://my-ai-mate-api.onrender.com
```

**访问以下链接测试：**

- **健康检查**: https://你的域名/health
- **API 文档**: https://你的域名/docs
- **根路径**: https://你的域名/

---

## 📝 注意事项

1. **免费服务限制**：
   - Render 免费服务在 15 分钟无活动后会休眠，首次访问需要等待几秒唤醒
   - Railway 有免费额度，超出后需要付费

2. **自定义域名**：
   - 部署后可以在服务设置中添加自定义域名

3. **环境变量**：
   - 如需添加环境变量，在服务设置中的 "Environment" 部分添加

---

## 🆘 遇到问题？

- Render 文档：https://render.com/docs
- Railway 文档：https://docs.railway.app
