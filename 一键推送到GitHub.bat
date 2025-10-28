@echo off
chcp 65001 >nul
echo ========================================
echo   一键推送 Django 项目到 GitHub
echo ========================================
echo.

REM 检查是否已经初始化 Git
if not exist ".git" (
    echo [1/5] 初始化 Git 仓库...
    git init
    echo ✓ Git 仓库初始化完成
    echo.
) else (
    echo [1/5] Git 仓库已存在，跳过初始化
    echo.
)

REM 添加所有文件
echo [2/5] 添加文件到暂存区...
git add .
echo ✓ 文件添加完成
echo.

REM 提交
echo [3/5] 提交到本地仓库...
git commit -m "Initial commit: Django学习资料分享平台 - 完整功能实现"
if errorlevel 1 (
    echo ⚠ 提交失败或没有新的更改
    echo.
)
echo.

REM 检查是否已经添加远程仓库
git remote | findstr origin >nul
if errorlevel 1 (
    echo [4/5] 添加远程仓库...
    git remote add origin https://github.com/xueyy-999/django-learning-platform.git
    echo ✓ 远程仓库添加完成
    echo.
) else (
    echo [4/5] 远程仓库已存在
    echo.
)

REM 推送
echo [5/5] 推送到 GitHub...
echo.
echo ========================================
echo 即将推送，请准备输入 GitHub 凭据
echo.
echo 用户名：xueyy-999
echo 密码：请输入你的 Personal Access Token
echo      （不是你的 GitHub 登录密码！）
echo.
echo 如果还没有 Token，按以下步骤创建：
echo 1. 打开 https://github.com/settings/tokens
echo 2. 点击 "Generate new token" → "Generate new token (classic)"
echo 3. 勾选 "repo" 所有选项
echo 4. 点击最下方 "Generate token"
echo 5. 复制 Token（只显示一次！）
echo ========================================
echo.

git branch -M main
git push -u origin main

if errorlevel 1 (
    echo.
    echo ❌ 推送失败！
    echo.
    echo 常见问题：
    echo 1. Token 错误 - 请重新创建 Token
    echo 2. 网络问题 - 检查网络连接
    echo 3. 仓库已有内容 - 需要先 git pull
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo ✓ 推送成功！
echo.
echo 项目已上传到：
echo https://github.com/xueyy-999/django-learning-platform
echo.
echo 现在可以访问查看你的项目了！
echo ========================================
echo.
pause

