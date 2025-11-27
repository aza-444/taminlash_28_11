from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search, name='search'),
    path('toggle-dark-mode/', views.toggle_dark_mode, name='toggle_dark_mode'),
]
