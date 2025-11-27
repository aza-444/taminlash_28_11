from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Page, Tender, Vacancy

def page_detail(request, slug):
    page = get_object_or_404(Page, slug=slug, is_active=True)
    return render(request, 'pages/detail.html', {'page': page})

def tender_list(request):
    tenders = Tender.objects.filter(is_active=True)
    paginator = Paginator(tenders, 10)
    page_num = request.GET.get('page')
    tenders = paginator.get_page(page_num)
    
    return render(request, 'pages/tender_list.html', {
        'tenders': tenders,
        'page_title': 'Tender va tanlovlar'
    })

def tender_detail(request, slug):
    tender = get_object_or_404(Tender, slug=slug, is_active=True)
    return render(request, 'pages/tender_detail.html', {'tender': tender})

def vacancy_list(request):
    vacancies = Vacancy.objects.filter(is_active=True)
    return render(request, 'pages/vacancy_list.html', {
        'vacancies': vacancies,
        'page_title': "Yangi ish o'rinlari"
    })

def vacancy_detail(request, slug):
    vacancy = get_object_or_404(Vacancy, slug=slug, is_active=True)
    return render(request, 'pages/vacancy_detail.html', {'vacancy': vacancy})
