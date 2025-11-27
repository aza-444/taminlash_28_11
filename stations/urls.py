from django.urls import path
from . import views

app_name = 'stations'

urlpatterns = [
    path('', views.station_list, name='list'),
    path('api/', views.stations_api, name='api'),
    path('modal/<int:pk>/', views.station_modal, name='modal'),
    path('<slug:slug>/', views.station_detail, name='detail'),
]
