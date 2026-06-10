from django.contrib import admin
from .models import SiteSettings, HelpFAQ


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """
    Singleton sozlamalar — faqat 1 ta instance.
    'Add' tugmasini yashirish, faqat tahrirlash.
    """
    fieldsets = (
        ('Sayt haqida', {
            'fields': ('site_name', 'site_description', 'site_tagline'),
        }),
        ('Hero bo\'limi', {
            'fields': ('hero_title', 'hero_subtitle', 'hero_cta_text'),
        }),
        ('Statistika (reklama uchun)', {
            'fields': ('display_ping', 'display_player_count', 'display_modes_count'),
            'description': 'Bu qiymatlar real serverlardan mustaqil — reklama maqsadida ko\'rsatiladi.',
        }),
        ('Ijtimoiy tarmoqlar', {
            'fields': ('discord_url', 'telegram_url', 'youtube_url', 'steam_group_url'),
        }),
        ('Aloqa', {
            'fields': ('support_email', 'support_telegram', 'address'),
        }),
    )

    def has_add_permission(self, request):
        # Faqat 1 ta bo'lishi kerak
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HelpFAQ)
class HelpFAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'icon', 'order', 'is_active', 'created_at']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active', 'icon']
    search_fields = ['question', 'answer']
    ordering = ['order']
