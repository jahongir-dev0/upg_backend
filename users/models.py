from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom user model — faqat Steam orqali autentifikatsiya.
    email/password login yo'q.
    """
    email = models.EmailField(unique=True, blank=True, null=True)
    avatar = models.URLField(max_length=500, blank=True, null=True)
    steam_id = models.CharField(max_length=50, unique=True, blank=True, null=True)
    steam_url = models.URLField(max_length=200, blank=True, null=True)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    is_premium = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    # username — Steam display name dan olinadi
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = 'Foydalanuvchi'
        verbose_name_plural = 'Foydalanuvchilar'
