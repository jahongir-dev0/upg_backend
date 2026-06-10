from django.contrib import admin
from .models import Server, ServerCategory


@admin.register(ServerCategory)
class ServerCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon', 'server_count']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

    def server_count(self, obj):
        return obj.servers.count()
    server_count.short_description = 'Serverlar soni'


@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'ip_address', 'port', 'category', 'map_name',
        'current_players', 'max_players', 'status', 'is_premium', 'price_per_hour',
    ]
    list_editable = ['status', 'current_players', 'map_name', 'is_premium', 'price_per_hour']
    list_filter = ['status', 'category', 'is_premium']
    search_fields = ['name', 'ip_address', 'map_name']
    ordering = ['-current_players']
    fieldsets = (
        ('Asosiy', {
            'fields': ('name', 'description', 'category'),
        }),
        ('Tarmoq', {
            'fields': ('ip_address', 'port'),
        }),
        ('O\'yin', {
            'fields': ('map_name', 'max_players', 'current_players', 'status'),
        }),
        ('Premium', {
            'fields': ('is_premium', 'price_per_hour'),
        }),
    )
