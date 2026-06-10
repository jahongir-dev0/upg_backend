from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'steam_id', 'balance', 'is_premium', 'created_at']
    list_filter = ['is_premium', 'is_active', 'is_staff']
    search_fields = ['username', 'steam_id', 'email']
    readonly_fields = ['steam_id', 'steam_url', 'created_at']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Steam', {'fields': ('steam_id', 'steam_url', 'avatar')}),
        ('UPG', {'fields': ('balance', 'is_premium')}),
    )
