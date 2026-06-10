from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = [
        'username', 'email', 'steam_id', 'balance',
        'is_premium', 'is_staff', 'created_at',
    ]
    list_filter = ['is_premium', 'is_staff', 'is_superuser', 'is_active']
    search_fields = ['username', 'email', 'steam_id']
    ordering = ['-created_at']

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Shaxsiy', {'fields': ('email', 'avatar')}),
        ('Steam', {'fields': ('steam_id', 'steam_url')}),
        ('Platforma', {'fields': ('balance', 'is_premium')}),
        ('Ruxsatlar', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ('collapse',),
        }),
        ('Sanalar', {'fields': ('last_login', 'date_joined', 'created_at')}),
    )
    readonly_fields = ['created_at', 'last_login', 'date_joined']

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'steam_id', 'balance'),
        }),
    )
