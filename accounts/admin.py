from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'username', 'is_period_mode', 'created_at')
    list_filter = ('is_period_mode', 'created_at')
    search_fields = ('email', 'username')
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('is_period_mode',)}),
    )
