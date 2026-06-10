from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Steam OpenID (social-auth)
    path('auth/', include('social_django.urls', namespace='social')),
    # API
    path('api/auth/', include('users.urls')),
    path('api/servers/', include('servers.urls')),
    path('api/orders/', include('orders.urls')),
    path('api/leaderboard/', include('leaderboard.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
