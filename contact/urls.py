from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('', views.contact_page, name='contact'),
    path('virtual/', views.virtual_reception, name='virtual'),
    path('survey/', views.survey_page, name='survey'),
    path('survey/submit/', views.survey_submit, name='survey_submit'),
]
