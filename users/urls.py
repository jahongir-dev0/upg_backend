from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    SteamTokenExchangeView,
    ProfileView,
    LogoutView,
    MeView,
)

urlpatterns = [
    # Steam → JWT ko'prik
    path('steam/token/', SteamTokenExchangeView.as_view(), name='steam-token-exchange'),
    # Token refresh
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    # Profil
    path('profile/', ProfileView.as_view(), name='profile'),
    path('me/', MeView.as_view(), name='me'),
    # Logout
    path('logout/', LogoutView.as_view(), name='logout'),
]

# Steam login URL social_django tomonidan boshqariladi:
#   GET  /auth/login/steam/       → Steam'ga redirect
#   GET  /auth/complete/steam/    → Steam callback, session o'rnatadi
#   Keyin frontend /api/auth/steam/token/ ga POST qilib JWT oladi
