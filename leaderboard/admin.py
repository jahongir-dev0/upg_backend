from django.contrib import admin
from .models import PlayerStats

@admin.register(PlayerStats)
class PlayerStatsAdmin(admin.ModelAdmin):
    list_display = ['user', 'kills', 'deaths', 'wins', 'rating']
