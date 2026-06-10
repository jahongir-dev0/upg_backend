from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['user', 'server', 'status', 'hours', 'total_price', 'created_at']
    list_filter = ['status']
