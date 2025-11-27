from django.contrib import admin
from .models import SiteSettings, Slider, QuickLink, Statistics, Partner, TrustStatistics

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'phone', 'email']

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active', 'created_at']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['title']

@admin.register(QuickLink)
class QuickLinkAdmin(admin.ModelAdmin):
    list_display = ['title', 'link', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['title']

@admin.register(Statistics)
class StatisticsAdmin(admin.ModelAdmin):
    list_display = ['title', 'value', 'unit', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']

@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ['name', 'link', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name']

@admin.register(TrustStatistics)
class TrustStatisticsAdmin(admin.ModelAdmin):
    list_display = ['total_calls', 'rating_5', 'rating_4', 'rating_3', 'rating_2', 'rating_1', 'updated_at']
