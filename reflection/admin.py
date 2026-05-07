from django.contrib import admin
from .models import ReflectionLog


@admin.register(ReflectionLog)
class ReflectionLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'input_text')
    list_filter = ('created_at', 'user')
    search_fields = ('user__email', 'input_text')
    readonly_fields = ('created_at', 'updated_at')
