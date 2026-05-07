from django.contrib import admin
from .models import PrayerLog


@admin.register(PrayerLog)
class PrayerLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'fajr', 'dhuhr', 'asr', 'maghrib', 'isha')
    list_filter = ('date', 'user')
    search_fields = ('user__email',)
