"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    """简单的首页视图"""
    html = """
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Django 学习</title>
        <style>
            body {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
            }
            .container {
                background: rgba(255, 255, 255, 0.1);
                backdrop-filter: blur(10px);
                border-radius: 20px;
                padding: 40px;
                box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
            }
            h1 {
                font-size: 3em;
                margin: 0 0 20px 0;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            }
            p {
                font-size: 1.2em;
                line-height: 1.6;
            }
            .success {
                background: rgba(76, 175, 80, 0.3);
                padding: 15px;
                border-radius: 10px;
                margin: 20px 0;
            }
            a {
                color: #ffd700;
                text-decoration: none;
                font-weight: bold;
            }
            a:hover {
                text-decoration: underline;
            }
            code {
                background: rgba(0,0,0,0.3);
                padding: 2px 8px;
                border-radius: 4px;
                font-family: 'Courier New', monospace;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎉 Django 已成功运行！</h1>
            <div class="success">
                <p>✅ 恭喜！你的 Django 开发服务器已经启动成功。</p>
            </div>
            <p>这是一个学习用的 Django 项目。你可以：</p>
            <ul>
                <li>访问 <a href="/admin/">管理后台</a>（需先创建超级用户）</li>
                <li>在 <code>mysite/urls.py</code> 添加新路由</li>
                <li>运行 <code>python manage.py startapp blog</code> 创建应用</li>
                <li>查看 <a href="https://docs.djangoproject.com/zh-hans/5.0/" target="_blank">Django 中文文档</a></li>
            </ul>
            <p style="margin-top: 30px; font-size: 0.9em; opacity: 0.8;">
                💡 提示：修改代码后会自动重载，刷新浏览器即可看到变化
            </p>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('blog/', include('blog.urls')),
]

