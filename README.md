# 📚 Django 学习资料分享平台

> 一个基于 Django 5.x 的学习资料分享系统，包含文章管理、分类筛选、评论功能和 RESTful API 接口。

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## ✨ 项目特点

- 🎨 **现代化 UI 设计** - 渐变背景、动画效果、响应式布局
- 📝 **完整的 CRUD 功能** - 学习资料的增删改查
- 🏷️ **分类管理系统** - 支持多分类筛选
- 💬 **匿名评论功能** - 访客可直接评论
- 🔒 **后台管理系统** - Django Admin 完整配置
- 🚀 **RESTful API** - 4种不同数据格式的接口
- 📱 **局域网访问** - 支持多设备访问

## 🖼️ 项目截图

### 首页
![首页](https://via.placeholder.com/800x400?text=首页截图)

### 学习资料列表
![列表页](https://via.placeholder.com/800x400?text=列表页截图)

### 文章详情
![详情页](https://via.placeholder.com/800x400?text=详情页截图)

## 🚀 快速开始

### 环境要求

- Python 3.11+
- pip

### 安装步骤

1. **克隆仓库**
```bash
git clone https://github.com/你的用户名/django-learning-platform.git
cd django-learning-platform
```

2. **创建虚拟环境**
```bash
python -m venv .venv

# Windows
.\.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **数据库迁移**
```bash
cd mysite
python manage.py makemigrations
python manage.py migrate
```

5. **创建超级用户**
```bash
python manage.py createsuperuser
# 输入用户名、邮箱、密码
```

6. **启动服务器**
```bash
python manage.py runserver
```

7. **访问应用**
- 首页：http://127.0.0.1:8000/
- 学习资料：http://127.0.0.1:8000/blog/
- 后台管理：http://127.0.0.1:8000/admin/

## 📁 项目结构

```
django-learning-platform/
├── mysite/                         # Django 项目
│   ├── manage.py                   # Django 管理脚本
│   ├── db.sqlite3                  # SQLite 数据库
│   ├── mysite/                     # 项目配置
│   │   ├── settings.py             # 配置文件
│   │   ├── urls.py                 # 主路由
│   │   ├── wsgi.py                 # WSGI 配置
│   │   └── asgi.py                 # ASGI 配置
│   └── blog/                       # Blog 应用
│       ├── models.py               # 数据模型（Article, Category, Comment）
│       ├── views.py                # 视图函数
│       ├── api_views.py            # API 接口视图
│       ├── urls.py                 # 应用路由
│       ├── admin.py                # 后台管理配置
│       ├── templates/              # 模板文件
│       │   └── blog/
│       │       ├── base.html       # 基础模板
│       │       ├── article_list.html
│       │       ├── article_detail.html
│       │       └── category_list.html
│       └── migrations/             # 数据库迁移文件
├── requirements.txt                # Python 依赖
├── .gitignore                      # Git 忽略文件
├── README.md                       # 项目说明
├── API接口测试文档.md               # API 测试文档
├── Django学习总结-知识点清单.md     # 学习笔记
└── 前端美化说明.md                  # 前端设计说明
```

## 📊 核心功能

### 1. 学习资料管理
- ✅ 资料发布与编辑
- ✅ 分类管理
- ✅ 状态管理（草稿/已发布）
- ✅ 浏览次数统计

### 2. 分类系统
- ✅ 多分类管理
- ✅ 分类筛选
- ✅ 分类统计

### 3. 评论功能
- ✅ 匿名评论
- ✅ 评论列表
- ✅ 评论管理

### 4. 后台管理
- ✅ Django Admin 自定义
- ✅ 列表显示优化
- ✅ 搜索和筛选
- ✅ 日期层级导航

## 🔌 API 接口

项目提供 4 个标准 RESTful API 接口：

### 接口 1：GET 参数
```
GET /blog/api/interface1/?name=张三&age=20
```

### 接口 2：x-www-form-urlencoded
```
POST /blog/api/interface2/
Content-Type: application/x-www-form-urlencoded
```

### 接口 3：form-data
```
POST /blog/api/interface3/
Content-Type: multipart/form-data
```

### 接口 4：JSON
```
POST /blog/api/interface4/
Content-Type: application/json

{
  "name": "张三",
  "age": 20
}
```

详细说明见 [API接口测试文档.md](API接口测试文档.md)

## 🎨 技术栈

### 后端
- **Django 5.2** - Web 框架
- **SQLite** - 数据库
- **Python 3.11** - 编程语言

### 前端
- **HTML5** - 页面结构
- **CSS3** - 样式设计
- **Django Templates** - 模板引擎

### 工具
- **Git** - 版本控制
- **Postman/Apifox** - API 测试
- **VS Code** - 开发工具

## 📖 数据模型

### Category（分类）
```python
- name: 分类名称
- created_at: 创建时间
```

### Article（文章）
```python
- title: 标题
- content: 内容
- summary: 摘要
- category: 所属分类（外键）
- author: 作者（外键到 User）
- status: 状态（draft/published）
- views: 浏览次数
- created_at: 创建时间
- updated_at: 更新时间
```

### Comment（评论）
```python
- article: 所属文章（外键）
- author_name: 评论者昵称
- content: 评论内容
- created_at: 创建时间
```

## 🌐 部署

### 局域网访问
```bash
python manage.py runserver 0.0.0.0:8000
```

访问地址：`http://你的IP:8000/`

### 生产环境部署
推荐使用：
- **Nginx** - 反向代理
- **Gunicorn** - WSGI 服务器
- **PostgreSQL** - 生产数据库
- **Redis** - 缓存

## 🤝 贡献

欢迎贡献代码！请遵循以下步骤：

1. Fork 本仓库
2. 创建新分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📝 待办事项

- [ ] 用户注册与登录
- [ ] 文章搜索功能
- [ ] 分页功能
- [ ] 文章标签系统
- [ ] Markdown 编辑器
- [ ] 文件上传功能
- [ ] 点赞功能
- [ ] Docker 部署

## 📄 开源协议

本项目采用 [MIT](LICENSE) 开源协议

## 👤 作者

**你的名字**
- GitHub: [@你的用户名](https://github.com/你的用户名)
- Email: your.email@example.com

## 🙏 致谢

- [Django 官方文档](https://docs.djangoproject.com/)
- [菜鸟教程](https://www.runoob.com/)
- 所有贡献者

## 📚 学习资源

- [Django学习总结-知识点清单.md](Django学习总结-知识点清单.md) - 项目知识点总结
- [前端美化说明.md](前端美化说明.md) - 前端设计说明
- [API接口测试文档.md](API接口测试文档.md) - API 使用文档

---

⭐ 如果这个项目对你有帮助，请给个 Star 吧！

