from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    ProductCategoryListView,
    PurchaseCreateView,
    PurchaseHistoryView,
)

urlpatterns = [
    path('products/', ProductListView.as_view(), name='product-list'),
    path('products/<slug:slug>/', ProductDetailView.as_view(), name='product-detail'),
    path('categories/', ProductCategoryListView.as_view(), name='shop-category-list'),
    path('purchase/', PurchaseCreateView.as_view(), name='purchase-create'),
    path('purchases/', PurchaseHistoryView.as_view(), name='purchase-history'),
]
