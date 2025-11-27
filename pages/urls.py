from django.urls import path
from . import views

app_name = 'pages'

urlpatterns = [
    path('tenders/', views.tender_list, name='tender_list'),
    path('tenders/<slug:slug>/', views.tender_detail, name='tender_detail'),
    path('vacancies/', views.vacancy_list, name='vacancy_list'),
    path('vacancies/<slug:slug>/', views.vacancy_detail, name='vacancy_detail'),
    path('<slug:slug>/', views.page_detail, name='detail'),
]
