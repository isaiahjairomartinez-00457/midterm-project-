from django.contrib import admin
from .models import AutomationTask, QuoteHistory, AutomationLog

@admin.register(AutomationTask)
class AutomationTaskAdmin(admin.ModelAdmin):
    list_display = ['name', 'task_type', 'is_active', 'schedule_time', 'last_run', 'next_run']
    list_filter = ['task_type', 'is_active']
    search_fields = ['name']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(QuoteHistory)
class QuoteHistoryAdmin(admin.ModelAdmin):
    list_display = ['quote_text', 'is_automated', 'generated_at', 'task']
    list_filter = ['is_automated', 'generated_at', 'task']
    search_fields = ['quote_text']
    readonly_fields = ['generated_at']

@admin.register(AutomationLog)
class AutomationLogAdmin(admin.ModelAdmin):
    list_display = ['task', 'level', 'message', 'timestamp']
    list_filter = ['level', 'timestamp', 'task']
    search_fields = ['message']
    readonly_fields = ['timestamp']
