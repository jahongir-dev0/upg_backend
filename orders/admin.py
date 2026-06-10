from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'user', 'server', 'status', 'hours',
        'total_price', 'started_at', 'expires_at', 'created_at',
    ]
    list_filter = ['status', 'created_at']
    search_fields = ['user__username', 'server__name']
    raw_id_fields = ['user', 'server']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    list_editable = ['status']

    fieldsets = (
        ('Asosiy', {
            'fields': ('user', 'server', 'status'),
        }),
        ('Narx va vaqt', {
            'fields': ('hours', 'total_price', 'started_at', 'expires_at'),
        }),
        ('Meta', {
            'fields': ('created_at',),
        }),
    )
