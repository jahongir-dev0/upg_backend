from django.contrib import admin
from .models import ProductCategory, Product, Purchase


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'product_type', 'price', 'original_price',
        'duration', 'is_popular', 'is_active', 'order',
    ]
    list_editable = ['price', 'is_popular', 'is_active', 'order']
    list_filter = ['product_type', 'duration', 'is_active', 'is_popular', 'category']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Asosiy', {
            'fields': ('name', 'slug', 'category', 'product_type', 'description', 'short_description'),
        }),
        ('Narx va muddat', {
            'fields': ('price', 'original_price', 'duration'),
        }),
        ('Xususiyatlar', {
            'fields': ('features', 'image'),
            'description': 'Features — JSON list formatida: ["Xususiyat 1", "Xususiyat 2"]',
        }),
        ('Ko\'rinish', {
            'fields': ('is_popular', 'is_active', 'order'),
        }),
    )


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['user', 'product', 'amount', 'status', 'created_at', 'completed_at']
    list_filter = ['status', 'created_at']
    search_fields = ['user__username', 'product__name']
    raw_id_fields = ['user', 'product']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
