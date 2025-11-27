from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.news_list, name='list'),
    path('videos/', views.video_list, name='video_list'),
    path('daily/', views.daily_data, name='daily_data'),
    path('category/<slug:slug>/', views.category_list, name='category'),
    path('video/<slug:slug>/', views.video_detail, name='video_detail'),
    path('<slug:slug>/', views.news_detail, name='detail'),
]
