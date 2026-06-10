from rest_framework import serializers
from .models import Order
from servers.serializers import ServerSerializer


class OrderSerializer(serializers.ModelSerializer):
    server = ServerSerializer(read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    is_expired = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'id', 'server', 'status', 'status_display',
            'hours', 'total_price', 'started_at',
            'expires_at', 'created_at', 'is_expired',
        ]
        read_only_fields = [
            'id', 'status', 'total_price',
            'started_at', 'expires_at', 'created_at',
        ]

    def get_is_expired(self, obj):
        from django.utils import timezone
        if obj.expires_at and obj.status == 'active':
            return obj.expires_at < timezone.now()
        return False


class OrderCreateSerializer(serializers.Serializer):
    server_id = serializers.IntegerField(min_value=1)
    hours = serializers.IntegerField(min_value=1, max_value=24)
