from rest_framework import serializers
from .models import Server, ServerCategory

class ServerCategorySerializer(serializers.ModelSerializer):
    server_count = serializers.SerializerMethodField()

    class Meta:
        model = ServerCategory
        fields = ['id', 'name', 'slug', 'icon', 'server_count']

    def get_server_count(self, obj):
        return obj.servers.filter(status='online').count()

class ServerSerializer(serializers.ModelSerializer):
    category = ServerCategorySerializer(read_only=True)
    category_id = serializers.IntegerField(write_only=True, required=False)
    connect_url = serializers.SerializerMethodField()
    player_percentage = serializers.SerializerMethodField()

    class Meta:
        model = Server
        fields = [
            'id', 'name', 'description', 'ip_address', 'port',
            'category', 'category_id', 'map_name', 'max_players',
            'current_players', 'status', 'is_premium', 'price_per_hour',
            'connect_url', 'player_percentage', 'created_at'
        ]

    def get_connect_url(self, obj):
        return f"steam://connect/{obj.ip_address}:{obj.port}"

    def get_player_percentage(self, obj):
        if obj.max_players == 0:
            return 0
        return round((obj.current_players / obj.max_players) * 100)
