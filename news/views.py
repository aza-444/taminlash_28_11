from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import News, Video, Category, DailyData

def news_list(request):
    news = News.objects.filter(is_active=True)
    paginator = Paginator(news, 12)
    page = request.GET.get('page')
    news = paginator.get_page(page)
    
    return render(request, 'news/list.html', {
        'news': news,
        'page_title': 'Yangiliklar'
    })

def news_detail(request, slug):
    news = get_object_or_404(News, slug=slug, is_active=True)
    news.views += 1
    news.save(update_fields=['views'])
    
    related_news = News.objects.filter(is_active=True).exclude(id=news.id)[:4]
    
    return render(request, 'news/detail.html', {
        'news': news,
        'related_news': related_news
    })

def category_list(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    news = News.objects.filter(category=category, is_active=True)
    paginator = Paginator(news, 12)
    page = request.GET.get('page')
    news = paginator.get_page(page)
    
    return render(request, 'news/list.html', {
        'news': news,
        'category': category,
        'page_title': category.name
    })

def video_list(request):
    videos = Video.objects.filter(is_active=True)
    paginator = Paginator(videos, 12)
    page = request.GET.get('page')
    videos = paginator.get_page(page)
    
    return render(request, 'news/video_list.html', {
        'videos': videos,
        'page_title': 'Videolar'
    })

def video_detail(request, slug):
    video = get_object_or_404(Video, slug=slug, is_active=True)
    video.views += 1
    video.save(update_fields=['views'])
    
    related_videos = Video.objects.filter(is_active=True).exclude(id=video.id)[:4]
    
    return render(request, 'news/video_detail.html', {
        'video': video,
        'related_videos': related_videos
    })

def daily_data(request):
    data = DailyData.objects.all()[:30]
    
    return render(request, 'news/daily_data.html', {
        'data': data,
        'page_title': "Kunlik ma'lumotlar"
    })
