from django.contrib import admin
from .models import PlayerStats


@admin.register(PlayerStats)
class PlayerStatsAdmin(admin.ModelAdmin):
    list_display = [
        'user', 'rating', 'kills', 'deaths', 'kd_ratio',
        'wins', 'losses', 'headshot_percentage', 'play_time_hours',
    ]
    list_filter = ['updated_at']
    search_fields = ['user__username']
    ordering = ['-rating']
    raw_id_fields = ['user']
    readonly_fields = ['updated_at']

    def kd_ratio(self, obj):
        return obj.kd_ratio
    kd_ratio.short_description = 'K/D'
