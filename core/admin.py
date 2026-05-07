from django.contrib import admin
from .models import DailyQuote


@admin.register(DailyQuote)
class DailyQuoteAdmin(admin.ModelAdmin):
    list_display = ('text', 'type', 'reference', 'created_at')
    list_filter = ('type', 'created_at')
    search_fields = ('text', 'reference')
