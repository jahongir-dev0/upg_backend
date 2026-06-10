from rest_framework import generics, filters
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Server, ServerCategory
from .serializers import ServerSerializer, ServerCategorySerializer


class ServerListView(generics.ListAPIView):
    """
    GET /api/servers/
    Queryparams:
      ?status=online|offline|maintenance
      ?category=competitive  (slug bo'yicha)
      ?search=dust2          (name, map_name, category__name)
      ?is_premium=true|false
      ?ordering=current_players,-current_players,name
    """
    queryset = Server.objects.select_related('category').all()
    serializer_class = ServerSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'is_premium']
    search_fields = ['name', 'map_name', 'category__name']
    ordering_fields = ['current_players', 'name', 'created_at']
    ordering = ['-current_players']


class ServerDetailView(generics.RetrieveAPIView):
    """
    GET /api/servers/<id>/
    """
    queryset = Server.objects.select_related('category').all()
    serializer_class = ServerSerializer
    permission_classes = [AllowAny]


class ServerCategoryListView(generics.ListAPIView):
    """
    GET /api/servers/categories/
    Har bir kategoriya bilan online server soni qaytaradi.
    Pagination o'chirilgan — to'liq list qaytaradi.
    """
    queryset = ServerCategory.objects.all()
    serializer_class = ServerCategorySerializer
    permission_classes = [AllowAny]
    pagination_class = None


class ServerStatsView(APIView):
    """
    GET /api/servers/stats/
    Umumiy statistika: jami serverlar, online, jami o'yinchilar.
    """
    permission_classes = [AllowAny]

    def get(self, request):
        total = Server.objects.count()
        online = Server.objects.filter(status='online').count()
        total_players = sum(
            s.current_players for s in Server.objects.filter(status='online')
        )
        max_capacity = sum(
            s.max_players for s in Server.objects.filter(status='online')
        )
        return Response({
            'total_servers': total,
            'online_servers': online,
            'offline_servers': total - online,
            'total_players': total_players,
            'max_capacity': max_capacity,
            'fill_percentage': round((total_players / max_capacity * 100), 1) if max_capacity else 0,
        })
