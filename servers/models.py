from django.db import models


class ServerCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Kategoriya'
        verbose_name_plural = 'Kategoriyalar'
        ordering = ['name']


class Server(models.Model):
    STATUS_CHOICES = [
        ('online', 'Online'),
        ('offline', 'Offline'),
        ('maintenance', 'Texnik ishlar'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    ip_address = models.CharField(max_length=50)
    port = models.IntegerField(default=27015)
    category = models.ForeignKey(
        ServerCategory, on_delete=models.SET_NULL,
        null=True, related_name='servers'
    )
    map_name = models.CharField(max_length=100, blank=True)
    max_players = models.IntegerField(default=20)
    current_players = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='online')
    is_premium = models.BooleanField(default=False)
    price_per_hour = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.ip_address}:{self.port})"

    class Meta:
        verbose_name = 'Server'
        verbose_name_plural = 'Serverlar'
        ordering = ['-current_players']
