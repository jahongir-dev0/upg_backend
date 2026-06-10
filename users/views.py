from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from django.conf import settings
from django.contrib.auth import get_user_model
from .serializers import UserProfileSerializer

User = get_user_model()


class SteamAuthCallbackView(APIView):
    """
    Steam OpenID callback qayta ishlash.
    social_django login'dan keyin frontend'ga JWT token yuboradi.

    Flow:
      1. Frontend → GET /auth/login/steam/  (social_django redirects to Steam)
      2. Steam    → GET /auth/complete/steam/  (social_django handles, creates user)
      3. social_django → redirect SOCIAL_AUTH_LOGIN_REDIRECT_URL (frontend callback URL)
         lekin biz JWT token berishimiz kerak, shuning uchun bu view ishlatilmaydi.

    Aslida JWT berish uchun social_django pipeline'da yoki signal'da qilish kerak.
    Shu sababli SteamTokenExchangeView ishlatamiz (quyida).
    """
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({'detail': 'Steam auth endpoint. /auth/login/steam/ ga o\'ting.'})


class SteamTokenExchangeView(APIView):
    """
    Steam auth muvaffaqiyatli bo'lgandan keyin session'dagi user'ga JWT beradi.
    social_django session-based auth dan JWT ga o'tkazuvchi ko'prik.

    URL: POST /api/auth/steam/token/
    Auth: Session (social_django uni o'rnatadi)
    Returns: {access, refresh, user}
    """
    permission_classes = [AllowAny]

    def post(self, request):
        # social_django session'da user_id saqlaydi
        user_id = request.session.get('_auth_user_id')
        if not user_id:
            return Response(
                {'detail': 'Steam autentifikatsiya amalga oshmagan. Avval /auth/login/steam/ ga kiring.'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        try:
            user = User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return Response(
                {'detail': 'Foydalanuvchi topilmadi.'},
                status=status.HTTP_404_NOT_FOUND
            )

        refresh = RefreshToken.for_user(user)
        # Session'ni tozalaymiz — JWT ishlatiladi endi
        request.session.flush()

        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': UserProfileSerializer(user).data,
        })


class ProfileView(generics.RetrieveUpdateAPIView):
    """
    GET  /api/auth/profile/  — profilni ko'rish
    PUT  /api/auth/profile/  — profilni yangilash (faqat username)
    PATCH /api/auth/profile/ — qisman yangilash
    """
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


class LogoutView(APIView):
    """
    POST /api/auth/logout/
    Refresh token'ni blacklist qiladi.
    Body: {"refresh": "<refresh_token>"}
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response(
                {'detail': 'refresh token kerak.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({'detail': 'Muvaffaqiyatli chiqildi.'})
        except TokenError:
            return Response(
                {'detail': 'Token yaroqsiz yoki muddati tugagan.'},
                status=status.HTTP_400_BAD_REQUEST
            )


class MeView(APIView):
    """
    GET /api/auth/me/
    Joriy login bo'lgan foydalanuvchi ma'lumotlari.
    Frontend har sahifa yuklanishida shu endpoint'ni chaqiradi.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserProfileSerializer(request.user).data)
