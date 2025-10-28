# 🔑 创建 GitHub Personal Access Token 教程

## 为什么需要 Token？

GitHub 不再支持用密码推送代码，必须使用 Personal Access Token（个人访问令牌）。

---

## 📝 创建步骤（5分钟）

### 第1步：登录 GitHub
打开：https://github.com

### 第2步：进入设置
点击右上角头像 → **Settings**（设置）

### 第3步：进入开发者设置
左侧菜单最下方 → **Developer settings**（开发者设置）

### 第4步：创建 Token
1. 点击 **Personal access tokens**
2. 点击 **Tokens (classic)**
3. 点击右上角 **Generate new token**
4. 选择 **Generate new token (classic)**

### 第5步：配置 Token
1. **Note**（备注）：填写 `Django项目推送`
2. **Expiration**（过期时间）：选择 `90 days`（90天）
3. **Select scopes**（选择权限）：
   - ✅ 勾选 **repo**（会自动勾选下面所有子选项）
   - 只需要勾选这一个就够了！

### 第6步：生成 Token
1. 滚动到页面最下方
2. 点击绿色按钮 **Generate token**
3. **立即复制 Token！**（只显示一次！）

### 第7步：保存 Token
**重要：Token 只显示一次，请立即复制保存！**

可以保存到：
- 记事本
- 密码管理器
- 安全的地方

---

## 🎯 使用 Token 推送

运行 `一键推送到GitHub.bat` 时：

1. **用户名**：输入 `xueyy-999`
2. **密码**：粘贴刚才复制的 Token

**注意：粘贴 Token 时不会显示字符，这是正常的！直接粘贴后按回车即可。**

---

## 🔗 直达链接

创建 Token：https://github.com/settings/tokens/new

---

## ❓ 常见问题

### Q1: Token 忘记保存了怎么办？
A: 重新创建一个新的 Token

### Q2: Token 过期了怎么办？
A: 重新创建一个新的 Token

### Q3: 推送时输入 Token 不显示？
A: 这是正常的安全设计，直接粘贴后按回车即可

### Q4: 提示 "Authentication failed"？
A: Token 错误，检查是否复制完整，或重新创建

---

## 📸 截图示例

### 创建 Token 页面应该是这样的：

```
Note: Django项目推送
Expiration: 90 days
Select scopes:
  ✅ repo
    ✅ repo:status
    ✅ repo_deployment
    ✅ public_repo
    ✅ repo:invite
    ✅ security_events
```

---

**按照这个教程，5分钟就能创建好 Token！** 🚀

