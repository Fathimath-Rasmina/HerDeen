from django.contrib import admin
from .models import DhikrLog


@admin.register(DhikrLog)
class DhikrLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'count', 'created_at')
    list_filter = ('date', 'user')
    search_fields = ('user__email',)
