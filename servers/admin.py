from django.contrib import admin
from .models import Server, ServerCategory

@admin.register(ServerCategory)
class ServerCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ['name', 'ip_address', 'port', 'category', 'status', 'current_players', 'max_players']
    list_filter = ['status', 'category', 'is_premium']
    search_fields = ['name', 'ip_address']
