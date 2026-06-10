from django.contrib import admin
from .models import SiteSettings, HelpFAQ


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Sayt haqida', {
            'fields': ('site_name', 'site_description', 'site_tagline'),
        }),
        ("Hero bo'limi", {
            'fields': ('hero_title', 'hero_subtitle', 'hero_cta_text'),
        }),
        ('Statistika', {
            'fields': ('display_ping', 'display_player_count', 'display_modes_count'),
        }),
        ('Ijtimoiy tarmoqlar', {
            'fields': ('discord_url', 'telegram_url', 'youtube_url', 'steam_group_url'),
        }),
        ('Aloqa', {
            'fields': ('support_email', 'support_telegram', 'address'),
        }),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HelpFAQ)
class HelpFAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'icon', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'icon']
    search_fields = ['question', 'answer']
    ordering = ['order']
