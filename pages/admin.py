from django.contrib import admin
from .models import Page, Tender, Vacancy

@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'is_active', 'show_in_menu', 'order', 'created_at']
    list_editable = ['is_active', 'show_in_menu', 'order']
    list_filter = ['is_active', 'show_in_menu']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Tender)
class TenderAdmin(admin.ModelAdmin):
    list_display = ['title', 'deadline', 'status', 'is_active', 'created_at']
    list_editable = ['status', 'is_active']
    list_filter = ['status', 'is_active']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ['title', 'department', 'deadline', 'is_active', 'created_at']
    list_editable = ['is_active']
    list_filter = ['is_active', 'department']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
