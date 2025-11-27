from django.contrib import admin
from .models import Contact, Survey, VirtualReception

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'status', 'created_at']
    list_editable = ['status']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'

@admin.register(Survey)
class SurveyAdmin(admin.ModelAdmin):
    list_display = ['session_id', 'completed', 'created_at', 'get_answers_count']
    list_filter = ['completed', 'created_at']
    readonly_fields = ['created_at', 'session_id']
    fieldsets = (
        ('Sessiya', {'fields': ('session_id', 'created_at')}),
        ('Javoblar', {'fields': ('question_1', 'question_2', 'question_3', 'question_4', 'question_5', 'question_6', 'question_7', 'question_8')}),
        ('Holat', {'fields': ('completed',)}),
    )
    
    def get_answers_count(self, obj):
        count = sum([1 for q in [obj.question_1, obj.question_2, obj.question_3, obj.question_4, 
                                  obj.question_5, obj.question_6, obj.question_7, obj.question_8] if q])
        return f"{count}/8"
    get_answers_count.short_description = "Javoblar"

@admin.register(VirtualReception)
class VirtualReceptionAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'message_type', 'subject', 'status', 'created_at']
    list_editable = ['status']
    list_filter = ['message_type', 'status', 'created_at']
    search_fields = ['full_name', 'email', 'subject', 'message']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'
