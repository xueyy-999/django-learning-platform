from django.urls import path
from . import views
from . import api_views

app_name = 'blog'

urlpatterns = [
    # 学习资料页面
    path('', views.article_list, name='article_list'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
    path('categories/', views.category_list, name='category_list'),
    
    # API 接口（老师作业要求）
    path('api/interface1/', api_views.interface1_param, name='api_interface1'),
    path('api/interface2/', api_views.interface2_form_urlencoded, name='api_interface2'),
    path('api/interface3/', api_views.interface3_form_data, name='api_interface3'),
    path('api/interface4/', api_views.interface4_json, name='api_interface4'),
]

