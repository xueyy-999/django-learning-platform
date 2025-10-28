from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    """学习资料分类"""
    name = models.CharField('分类名称', max_length=100)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    
    class Meta:
        verbose_name = '学习资料分类'
        verbose_name_plural = '学习资料分类'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class Article(models.Model):
    """学习资料"""
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('published', '已发布'),
    ]
    
    title = models.CharField('资料标题', max_length=200)
    content = models.TextField('资料内容')
    summary = models.CharField('资料简介', max_length=300, blank=True)
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        verbose_name='分类',
        related_name='articles'
    )
    author = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        verbose_name='作者',
        related_name='articles'
    )
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='draft')
    views = models.IntegerField('浏览次数', default=0)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '学习资料'
        verbose_name_plural = '学习资料'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def increase_views(self):
        """增加浏览次数"""
        self.views += 1
        self.save(update_fields=['views'])


class Comment(models.Model):
    """评论模型"""
    article = models.ForeignKey(
        Article, 
        on_delete=models.CASCADE, 
        verbose_name='文章',
        related_name='comments'
    )
    author_name = models.CharField('作者昵称', max_length=100)
    content = models.TextField('评论内容')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    
    class Meta:
        verbose_name = '评论'
        verbose_name_plural = '评论'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.author_name} 评论了 {self.article.title}'

