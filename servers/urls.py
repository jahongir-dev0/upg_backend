from django.urls import path
from .views import (
    ServerListView,
    ServerDetailView,
    ServerCategoryListView,
    ServerStatsView,
)

urlpatterns = [
    path('', ServerListView.as_view(), name='server-list'),
    path('stats/', ServerStatsView.as_view(), name='server-stats'),
    path('categories/', ServerCategoryListView.as_view(), name='category-list'),
    path('<int:pk>/', ServerDetailView.as_view(), name='server-detail'),
]
