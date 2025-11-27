from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Slider, Statistics, QuickLink, Partner, TrustStatistics
from news.models import News, Video
from stations.models import Station
from contact.models import SurveyQuestion, SurveyAnswer

def home(request):
    sliders = Slider.objects.filter(is_active=True)
    statistics = Statistics.objects.filter(is_active=True)
    quick_links = QuickLink.objects.filter(is_active=True)
    partners = Partner.objects.filter(is_active=True)
    trust_stats = TrustStatistics.objects.first()
    latest_news = News.objects.filter(is_active=True)[:4]
    latest_videos = Video.objects.filter(is_active=True)[:4]
    stations = Station.objects.filter(is_active=True)
    
    context = {
        'sliders': sliders,
        'statistics': statistics,
        'quick_links': quick_links,
        'partners': partners,
        'trust_stats': trust_stats,
        'latest_news': latest_news,
        'latest_videos': latest_videos,
        'stations': stations,
    }
    return render(request, 'core/home.html', context)

def search(request):
    query = request.GET.get('q', '')
    results = []
    if query:
        from news.models import News
        from pages.models import Page
        news_results = News.objects.filter(title__icontains=query, is_active=True)
        page_results = Page.objects.filter(title__icontains=query, is_active=True)
        results = list(news_results) + list(page_results)
    
    return render(request, 'core/search.html', {'query': query, 'results': results})

def toggle_dark_mode(request):
    if request.method == 'POST':
        dark_mode = request.session.get('dark_mode', False)
        request.session['dark_mode'] = not dark_mode
        return JsonResponse({'dark_mode': not dark_mode})
    return JsonResponse({'error': 'Invalid request'}, status=400)

def get_survey_questions(request):
    questions = SurveyQuestion.objects.filter(is_active=True).order_by('step')
    questions_data = []
    
    for q in questions:
        answers = list(SurveyAnswer.objects.filter(question=q).values_list('answer_text', flat=True))
        questions_data.append({
            'step': q.step,
            'question': q.question,
            'type': q.question_type,
            'answers': answers
        })
    
    return JsonResponse({'success': True, 'questions': questions_data})
