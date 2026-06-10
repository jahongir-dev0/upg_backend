from django.urls import path
from .views import SiteSettingsView, HelpFAQListView

urlpatterns = [
    path('settings/', SiteSettingsView.as_view(), name='site-settings'),
    path('faq/', HelpFAQListView.as_view(), name='faq-list'),
]
