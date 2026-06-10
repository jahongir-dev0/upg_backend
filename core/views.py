from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import generics
from .models import SiteSettings, HelpFAQ
from .serializers import SiteSettingsSerializer, HelpFAQSerializer


class SiteSettingsView(APIView):
    """
    GET /api/site/settings/
    Saytning barcha sozlamalarini qaytaradi (hero, stats, social links).
    Frontend bu endpoint'ni har sahifa yuklanishida chaqiradi.
    """
    permission_classes = [AllowAny]

    def get(self, request):
        settings = SiteSettings.load()
        return Response(SiteSettingsSerializer(settings).data)


class HelpFAQListView(generics.ListAPIView):
    """
    GET /api/site/faq/
    Yordam sahifasi uchun FAQ savollar ro'yxati.
    Pagination o'chirilgan — barcha FAQ lar bir yo'la qaytadi.
    """
    serializer_class = HelpFAQSerializer
    permission_classes = [AllowAny]
    pagination_class = None

    def get_queryset(self):
        return HelpFAQ.objects.filter(is_active=True)
