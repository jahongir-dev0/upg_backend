from rest_framework import serializers
from .models import Product, ProductCategory, Purchase


class ProductCategorySerializer(serializers.ModelSerializer):
    product_count = serializers.SerializerMethodField()

    class Meta:
        model = ProductCategory
        fields = ['id', 'name', 'slug', 'icon', 'product_count']

    def get_product_count(self, obj):
        return obj.products.filter(is_active=True).count()


class ProductSerializer(serializers.ModelSerializer):
    category = ProductCategorySerializer(read_only=True)
    discount_percentage = serializers.IntegerField(read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'description', 'short_description',
            'category', 'product_type', 'price', 'original_price',
            'duration', 'features', 'image', 'is_popular',
            'discount_percentage', 'created_at',
        ]


class PurchaseSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Purchase
        fields = [
            'id', 'product', 'status', 'status_display',
            'amount', 'created_at', 'completed_at',
        ]


class PurchaseCreateSerializer(serializers.Serializer):
    product_id = serializers.IntegerField(min_value=1)
