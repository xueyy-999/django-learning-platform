from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Article, Category, Comment


def article_list(request):
    """文章列表"""
    articles = Article.objects.filter(status='published').select_related('category', 'author')
    categories = Category.objects.all()
    
    # 分类筛选
    category_id = request.GET.get('category')
    if category_id:
        articles = articles.filter(category_id=category_id)
    
    context = {
        'articles': articles,
        'categories': categories,
        'current_category': category_id,
    }
    return render(request, 'blog/article_list.html', context)


def article_detail(request, pk):
    """文章详情"""
    article = get_object_or_404(Article, pk=pk, status='published')
    article.increase_views()  # 增加浏览次数
    
    comments = article.comments.all()
    
    # 处理评论提交
    if request.method == 'POST':
        author_name = request.POST.get('author_name', '').strip()
        content = request.POST.get('content', '').strip()
        
        if author_name and content:
            Comment.objects.create(
                article=article,
                author_name=author_name,
                content=content
            )
            messages.success(request, '评论发表成功！')
            return redirect('blog:article_detail', pk=pk)
        else:
            messages.error(request, '请填写完整的评论信息！')
    
    context = {
        'article': article,
        'comments': comments,
    }
    return render(request, 'blog/article_detail.html', context)


def category_list(request):
    """分类列表"""
    categories = Category.objects.all()
    context = {
        'categories': categories,
    }
    return render(request, 'blog/category_list.html', context)

