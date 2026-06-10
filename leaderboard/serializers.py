from rest_framework import serializers
from .models import PlayerStats


class LeaderboardSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    # URLField ishlatamiz (model'da URLField) + null bo'lsa muammo yo'q
    avatar = serializers.URLField(source='user.avatar', allow_null=True, read_only=True)
    steam_url = serializers.URLField(source='user.steam_url', allow_null=True, read_only=True)
    is_premium = serializers.BooleanField(source='user.is_premium', read_only=True)
    kd_ratio = serializers.FloatField(read_only=True)

    class Meta:
        model = PlayerStats
        fields = [
            'username', 'avatar', 'steam_url', 'is_premium',
            'kills', 'deaths', 'assists',
            'wins', 'losses', 'headshot_percentage',
            'play_time_hours', 'rating', 'kd_ratio',
        ]
