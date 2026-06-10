from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Steam OpenID (social-auth)
    path('auth/', include('social_django.urls', namespace='social')),
    # API
    path('api/site/', include('core.urls')),
    path('api/auth/', include('users.urls')),
    path('api/servers/', include('servers.urls')),
    path('api/orders/', include('orders.urls')),
    path('api/leaderboard/', include('leaderboard.urls')),
    path('api/shop/', include('shop.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Admin panel ko'rinishi
admin.site.site_header = "UPG Admin"
admin.site.site_title = "UPG CS2 Platform"
admin.site.index_title = "Boshqaruv paneli"
