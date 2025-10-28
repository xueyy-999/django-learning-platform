# Django 接口开发作业项目

## 📁 核心文件（老师检查）

### 项目配置
- `mysite/settings.py` - 第40行已注册 blog 应用
- `mysite/urls.py` - 第102行包含 blog 路由

### blog 应用
- `blog/models.py` - 数据模型
- `blog/views.py` - 页面视图
- **`blog/api_views.py`** - ⭐ 4个API接口（作业要求）
- **`blog/urls.py`** - ⭐ 路由配置（第14-17行是API路由）
- `blog/admin.py` - 后台管理

## 🚀 快速启动

```bash
python manage.py runserver
```

## 📡 API 接口

| 接口 | 地址 | 方法 |
|------|------|------|
| 接口1 | /blog/api/interface1/?name=张三 | GET |
| 接口2 | /blog/api/interface2/ | POST |
| 接口3 | /blog/api/interface3/ | POST |
| 接口4 | /blog/api/interface4/ | POST |

详细说明见项目根目录的《API接口测试文档.md》

