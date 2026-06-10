from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.utils import timezone
from django.db import transaction
from .models import Product, ProductCategory, Purchase
from .serializers import (
    ProductSerializer, ProductCategorySerializer,
    PurchaseSerializer, PurchaseCreateSerializer,
)


class ProductListView(generics.ListAPIView):
    """
    GET /api/shop/products/
    Barcha faol mahsulotlar ro'yxati.
    Filters: ?category=premium&type=subscription&is_popular=true
    """
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs = Product.objects.filter(is_active=True).select_related('category')
        category = self.request.query_params.get('category')
        product_type = self.request.query_params.get('type')
        is_popular = self.request.query_params.get('is_popular')

        if category:
            qs = qs.filter(category__slug=category)
        if product_type:
            qs = qs.filter(product_type=product_type)
        if is_popular and is_popular.lower() == 'true':
            qs = qs.filter(is_popular=True)
        return qs


class ProductDetailView(generics.RetrieveAPIView):
    """
    GET /api/shop/products/<slug>/
    """
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    lookup_field = 'slug'

    def get_queryset(self):
        return Product.objects.filter(is_active=True).select_related('category')


class ProductCategoryListView(generics.ListAPIView):
    """
    GET /api/shop/categories/
    Pagination o'chirilgan.
    """
    serializer_class = ProductCategorySerializer
    permission_classes = [AllowAny]
    pagination_class = None

    def get_queryset(self):
        return ProductCategory.objects.filter(is_active=True)


class PurchaseCreateView(APIView):
    """
    POST /api/shop/purchase/
    Body: {"product_id": 1}
    Balansdan mahsulot narxini kamaytiradi va xaridni yaratadi.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = PurchaseCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        product_id = serializer.validated_data['product_id']

        try:
            product = Product.objects.get(id=product_id, is_active=True)
        except Product.DoesNotExist:
            return Response(
                {'detail': 'Mahsulot topilmadi.'},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            with transaction.atomic():
                user = type(request.user).objects.select_for_update().get(pk=request.user.pk)

                if user.balance < product.price:
                    return Response(
                        {
                            'detail': 'Balansingiz yetarli emas.',
                            'required': float(product.price),
                            'available': float(user.balance),
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

                purchase = Purchase.objects.create(
                    user=user,
                    product=product,
                    amount=product.price,
                    status='completed',
                    completed_at=timezone.now(),
                )

                user.balance -= product.price
                user.save(update_fields=['balance'])

                # Premium obuna bo'lsa — userni premium qilish
                if product.product_type == 'subscription':
                    user.is_premium = True
                    user.save(update_fields=['is_premium'])

        except Exception:
            return Response(
                {'detail': "Xarid yaratishda xatolik yuz berdi."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return Response(
            PurchaseSerializer(purchase).data,
            status=status.HTTP_201_CREATED
        )


class PurchaseHistoryView(generics.ListAPIView):
    """
    GET /api/shop/purchases/
    Foydalanuvchining xaridlar tarixi.
    """
    serializer_class = PurchaseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Purchase.objects.filter(
            user=self.request.user
        ).select_related('product', 'product__category')
