# ⚡ 超快速部署 - 只需点击链接！

## 🎯 目标：5 分钟内获得可访问的 API 链接

---

## 📝 第一步：创建 GitHub 仓库

👉 **点击这里创建新仓库**：https://github.com/new

**填写信息：**
- Repository name: `my-ai-mate`
- 选择 **Public** ✅
- **不要**勾选 "Initialize with README"
- 点击 "Create repository"

---

## 📤 第二步：推送代码到 GitHub

**复制粘贴以下命令到终端：**

```bash
cd /Users/dikuang/Work/Cursor_LF/AI_Project/my_ai_mate
git add .
git commit -m "Initial commit: FastAPI health check service"
git branch -M main
git remote add origin https://github.com/你的用户名/my-ai-mate.git
git push -u origin main
```

⚠️ **记得将 `你的用户名` 替换为你的 GitHub 用户名！**

---

## 🚀 第三步：部署到 Render（获取链接）

👉 **直接点击这个链接开始部署**：https://dashboard.render.com/new

**操作步骤：**

1. **登录 Render**
   - 如果没有账户，点击 "Sign Up" 使用 GitHub 账号登录（推荐）

2. **创建 Web Service**
   - 点击 "New" → "Web Service"
   - 如果提示连接 GitHub，点击 "Connect GitHub" 并授权

3. **选择仓库**
   - 在仓库列表中找到并选择 `my-ai-mate`
   - 点击 "Connect"

4. **配置服务**（大部分会自动填充，只需确认）
   - **Name**: `my-ai-mate-api`（或任意名称）
   - **Region**: 选择 `Singapore` 或 `Frankfurt`
   - **Branch**: `main`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

5. **点击 "Create Web Service"**

6. **等待部署**（约 2-3 分钟）
   - 可以看到实时构建日志
   - 部署成功后状态会显示 "Live" ✅

7. **获取你的链接** 🎉
   - 部署完成后，在服务页面顶部会显示你的链接
   - 类似：`https://my-ai-mate-api.onrender.com`

---

## ✅ 第四步：测试你的 API

部署成功后，访问以下链接：

- **健康检查**: `https://你的域名/health`
- **API 文档**: `https://你的域名/docs`
- **根路径**: `https://你的域名/`

---

## 🎉 完成！

现在你有了一个可以随时访问的 API 链接！

---

## 💡 提示

- **免费服务限制**：Render 免费服务在 15 分钟无活动后会休眠，首次访问需要等待几秒唤醒
- **自定义域名**：可以在 Render 服务设置中添加自定义域名
- **查看日志**：在 Render 服务页面可以查看实时日志

---

## 🆘 遇到问题？

- 查看详细部署指南：[DEPLOY.md](./DEPLOY.md)
- Render 文档：https://render.com/docs

