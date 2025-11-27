from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Station

def station_list(request):
    stations = Station.objects.filter(is_active=True)
    return render(request, 'stations/list.html', {
        'stations': stations,
        'page_title': 'Stansiyalar'
    })

def station_detail(request, slug):
    station = get_object_or_404(Station, slug=slug, is_active=True)
    return render(request, 'stations/detail.html', {'station': station})

def stations_api(request):
    stations = Station.objects.filter(is_active=True).values(
        'id', 'name', 'slug', 'station_type', 'short_description',
        'latitude', 'longitude', 'installed_capacity', 'actual_capacity',
        'electricity_produced', 'heat_produced'
    )
    return JsonResponse(list(stations), safe=False)

def station_modal(request, pk):
    station = get_object_or_404(Station, pk=pk, is_active=True)
    return render(request, 'stations/modal.html', {'station': station})
