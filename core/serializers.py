from rest_framework import serializers
from .models import SiteSettings, HelpFAQ


class SiteSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSettings
        fields = [
            'site_name', 'site_description', 'site_tagline',
            'hero_title', 'hero_subtitle', 'hero_cta_text',
            'display_ping', 'display_player_count', 'display_modes_count',
            'discord_url', 'telegram_url', 'youtube_url', 'steam_group_url',
            'support_email', 'support_telegram', 'address',
        ]


class HelpFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = HelpFAQ
        fields = ['id', 'question', 'answer', 'icon', 'order']
