from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class UserProfileSerializer(serializers.ModelSerializer):
    """
    Foydalanuvchi profil serializer.
    Faqat o'qish/yangilash — parol yo'q.
    """
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'avatar',
            'steam_id', 'steam_url', 'balance',
            'is_premium', 'created_at',
        ]
        read_only_fields = [
            'id', 'email', 'steam_id', 'steam_url',
            'balance', 'is_premium', 'created_at',
        ]


class UserPublicSerializer(serializers.ModelSerializer):
    """
    Boshqa foydalanuvchilar uchun public profil (leaderboard'da ishlatiladi).
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'avatar', 'steam_url', 'is_premium']
