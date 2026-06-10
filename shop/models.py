from django.db import models
from django.conf import settings


class ProductCategory(models.Model):
    """Do'kon mahsulot kategoriyalari"""
    name = models.CharField(max_length=100, verbose_name='Nomi')
    slug = models.SlugField(unique=True, verbose_name='Slug')
    icon = models.CharField(max_length=50, blank=True, verbose_name='Ikonka')
    order = models.IntegerField(default=0, verbose_name='Tartib')
    is_active = models.BooleanField(default=True, verbose_name='Faol')

    class Meta:
        verbose_name = 'Mahsulot kategoriyasi'
        verbose_name_plural = 'Mahsulot kategoriyalari'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Product(models.Model):
    """Do'kon mahsulotlari — Premium, VIP, server ijara paketlari va h.k."""
    TYPE_CHOICES = [
        ('subscription', 'Obuna'),
        ('server_rental', 'Server ijarasi'),
        ('balance', 'Balans to\'ldirish'),
        ('skin', 'Skin / Sticker'),
        ('other', 'Boshqa'),
    ]

    DURATION_CHOICES = [
        ('once', 'Bir martalik'),
        ('daily', 'Kunlik'),
        ('weekly', 'Haftalik'),
        ('monthly', 'Oylik'),
        ('yearly', 'Yillik'),
        ('permanent', 'Doimiy'),
    ]

    name = models.CharField(max_length=200, verbose_name='Nomi')
    slug = models.SlugField(unique=True, verbose_name='Slug')
    description = models.TextField(verbose_name='Tavsif')
    short_description = models.CharField(
        max_length=300, blank=True,
        verbose_name='Qisqa tavsif'
    )
    category = models.ForeignKey(
        ProductCategory, on_delete=models.SET_NULL,
        null=True, related_name='products',
        verbose_name='Kategoriya'
    )
    product_type = models.CharField(
        max_length=20, choices=TYPE_CHOICES, default='other',
        verbose_name='Tur'
    )
    price = models.DecimalField(
        max_digits=10, decimal_places=2,
        verbose_name='Narx (UZS)'
    )
    original_price = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True,
        verbose_name='Eski narx (chegirma uchun)'
    )
    duration = models.CharField(
        max_length=20, choices=DURATION_CHOICES, default='once',
        verbose_name='Muddat'
    )
    features = models.JSONField(
        default=list, blank=True,
        verbose_name="Xususiyatlar (JSON list)",
        help_text='["Maxsus serverlar", "Priority queue", "VIP badge"]'
    )
    image = models.ImageField(
        upload_to='shop/products/', blank=True, null=True,
        verbose_name='Rasm'
    )
    is_popular = models.BooleanField(default=False, verbose_name='Mashhur')
    is_active = models.BooleanField(default=True, verbose_name='Faol')
    order = models.IntegerField(default=0, verbose_name='Tartib')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Mahsulot'
        verbose_name_plural = 'Mahsulotlar'
        ordering = ['order', '-created_at']

    def __str__(self):
        return f'{self.name} — {self.price} UZS'

    @property
    def discount_percentage(self):
        if self.original_price and self.original_price > self.price:
            return round((1 - self.price / self.original_price) * 100)
        return 0


class Purchase(models.Model):
    """Xarid tarixi"""
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('completed', 'Bajarildi'),
        ('cancelled', 'Bekor qilindi'),
        ('refunded', 'Qaytarildi'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name='purchases', verbose_name='Foydalanuvchi'
    )
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE,
        related_name='purchases', verbose_name='Mahsulot'
    )
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='pending',
        verbose_name='Holat'
    )
    amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        verbose_name='To\'langan summa'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = 'Xarid'
        verbose_name_plural = 'Xaridlar'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} → {self.product.name}'
