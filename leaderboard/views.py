from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import PlayerStats
from .serializers import LeaderboardSerializer


class LeaderboardView(generics.ListAPIView):
    """
    GET /api/leaderboard/
    Top 50 o'yinchi, reyting bo'yicha.
    """
    serializer_class = LeaderboardSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return (
            PlayerStats.objects
            .select_related('user')
            .order_by('-rating')[:50]
        )
