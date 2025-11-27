from django.contrib import admin
from .models import Station, StationGallery

class StationGalleryInline(admin.TabularInline):
    model = StationGallery
    extra = 1

@admin.register(Station)
class StationAdmin(admin.ModelAdmin):
    list_display = ['name', 'station_type', 'installed_capacity', 'actual_capacity', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['station_type', 'is_active']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [StationGalleryInline]
    
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('name', 'slug', 'station_type', 'description', 'short_description', 'image')
        }),
        ('Joylashuv', {
            'fields': ('latitude', 'longitude', 'address')
        }),
        ('Texnik ko\'rsatkichlar', {
            'fields': ('installed_capacity', 'actual_capacity', 'electricity_produced', 'heat_produced', 'employees', 'founded_year')
        }),
        ('Aloqa', {
            'fields': ('phone', 'email', 'website')
        }),
        ('Sozlamalar', {
            'fields': ('order', 'is_active')
        }),
    )
