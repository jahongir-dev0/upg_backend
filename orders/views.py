from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from django.db import transaction
from datetime import timedelta
from .models import Order
from .serializers import OrderSerializer, OrderCreateSerializer
from servers.models import Server


class OrderListView(generics.ListAPIView):
    """
    GET /api/orders/
    Faqat o'z buyurtmalarini ko'radi.
    """
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(
            user=self.request.user
        ).select_related('server', 'server__category')


class ActiveOrderListView(APIView):
    """
    GET /api/orders/active/
    Faqat faol (status='active') buyurtmalar.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        now = timezone.now()
        # Muddati tugagan faol orderlarni avtomatik yangilash
        Order.objects.filter(
            user=request.user,
            status='active',
            expires_at__lt=now
        ).update(status='expired')

        active_orders = Order.objects.filter(
            user=request.user,
            status='active'
        ).select_related('server', 'server__category')

        return Response(OrderSerializer(active_orders, many=True).data)


class OrderCreateView(APIView):
    """
    POST /api/orders/create/
    Body: {"server_id": 1, "hours": 2}
    
    Atomic transaction: balance kamaytirish va order yaratish bitta operatsiyada.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Input validation
        input_serializer = OrderCreateSerializer(data=request.data)
        if not input_serializer.is_valid():
            return Response(input_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        server_id = input_serializer.validated_data['server_id']
        hours = input_serializer.validated_data['hours']

        try:
            server = Server.objects.get(id=server_id)
        except Server.DoesNotExist:
            return Response(
                {'detail': 'Server topilmadi.'},
                status=status.HTTP_404_NOT_FOUND
            )

        if server.status != 'online':
            return Response(
                {'detail': 'Bu server hozir mavjud emas.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        total_price = server.price_per_hour * hours

        # Atomic: balance kamaytirish + order yaratish bitta tranzaksiyada
        try:
            with transaction.atomic():
                # Foydalanuvchini lock qilamiz (race condition oldini olish)
                user = type(request.user).objects.select_for_update().get(pk=request.user.pk)

                if user.balance < total_price:
                    return Response(
                        {
                            'detail': 'Balansingiz yetarli emas.',
                            'required': float(total_price),
                            'available': float(user.balance),
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

                now = timezone.now()
                order = Order.objects.create(
                    user=user,
                    server=server,
                    hours=hours,
                    total_price=total_price,
                    status='active',
                    started_at=now,
                    expires_at=now + timedelta(hours=hours),
                )

                user.balance -= total_price
                user.save(update_fields=['balance'])

        except Exception as e:
            return Response(
                {'detail': 'Buyurtma yaratishda xatolik yuz berdi.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return Response(
            OrderSerializer(order).data,
            status=status.HTTP_201_CREATED
        )


class OrderDetailView(generics.RetrieveAPIView):
    """
    GET /api/orders/<id>/
    Faqat o'z buyurtmasini ko'ra oladi.
    """
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(
            user=self.request.user
        ).select_related('server', 'server__category')


class OrderCancelView(APIView):
    """
    POST /api/orders/<id>/cancel/
    Faqat 'pending' yoki 'active' statusdagi orderlarni bekor qilish.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            order = Order.objects.select_for_update().get(
                pk=pk, user=request.user
            )
        except Order.DoesNotExist:
            return Response(
                {'detail': 'Buyurtma topilmadi.'},
                status=status.HTTP_404_NOT_FOUND
            )

        if order.status not in ('pending', 'active'):
            return Response(
                {'detail': 'Bu buyurtmani bekor qilib bo\'lmaydi.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        with transaction.atomic():
            # Balansni qaytaramiz (agar active bo'lsa qolgan vaqtga proporsional)
            if order.status == 'active' and order.expires_at:
                now = timezone.now()
                if order.expires_at > now:
                    remaining = (order.expires_at - now).total_seconds() / 3600
                    total_hours = order.hours
                    refund = order.total_price * (remaining / total_hours)
                    user = type(request.user).objects.select_for_update().get(pk=request.user.pk)
                    user.balance += refund
                    user.save(update_fields=['balance'])

            order.status = 'cancelled'
            order.save(update_fields=['status'])

        return Response({'detail': 'Buyurtma bekor qilindi.'})
