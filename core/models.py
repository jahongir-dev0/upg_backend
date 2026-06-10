from django.db import models


class SiteSettings(models.Model):
    """
    Sayt uchun global sozlamalar — admin paneldan boshqariladi.
    Faqat 1 ta instance bo'lishi kerak (Singleton pattern).
    """
    # ─── Sayt haqida ─────────────────────────────────────────────────────
    site_name = models.CharField(
        max_length=100, default='UPG',
        verbose_name='Sayt nomi'
    )
    site_description = models.TextField(
        default="O'zbekiston o'yinchilari uchun eng yaxshi CS2 platformasi",
        verbose_name='Sayt tavsifi'
    )
    site_tagline = models.CharField(
        max_length=200, default="CS2 Platforma · O'zbekiston",
        verbose_name='Tagline (badge)'
    )

    # ─── Hero bo'limi ────────────────────────────────────────────────────
    hero_title = models.CharField(
        max_length=200, default="O'yna. Yut. Hukmronlik qil",
        verbose_name='Hero sarlavha'
    )
    hero_subtitle = models.TextField(
        default="O'zbekiston o'yinchilari uchun eng yaxshi CS2 platformasi. O'nlab rejimlar, minimal ping va adolatli o'yinlar.",
        verbose_name='Hero tavsif'
    )
    hero_cta_text = models.CharField(
        max_length=100, default="O'ynashni boshlash",
        verbose_name='Hero tugma matni'
    )

    # ─── Statistika (qo'lda boshqariladigan qiymatlar) ───────────────────
    display_ping = models.IntegerField(
        default=20,
        verbose_name="Ko'rsatiladigan ping (ms)"
    )
    display_player_count = models.IntegerField(
        default=5000,
        verbose_name="Jami o'yinchilar soni (reklama uchun)"
    )
    display_modes_count = models.IntegerField(
        default=12,
        verbose_name="Rejimlar soni"
    )

    # ─── Ijtimoiy tarmoqlar ──────────────────────────────────────────────
    discord_url = models.URLField(blank=True, null=True, verbose_name='Discord')
    telegram_url = models.URLField(blank=True, null=True, verbose_name='Telegram')
    youtube_url = models.URLField(blank=True, null=True, verbose_name='YouTube')
    steam_group_url = models.URLField(blank=True, null=True, verbose_name='Steam guruh')

    # ─── Aloqa ───────────────────────────────────────────────────────────
    support_email = models.EmailField(
        default='support@upg.uz',
        verbose_name='Support email'
    )
    support_telegram = models.CharField(
        max_length=100, default='@upg_support',
        verbose_name='Support Telegram'
    )
    address = models.CharField(
        max_length=200, default="Toshkent, O'zbekiston",
        verbose_name='Manzil'
    )

    # ─── Meta ────────────────────────────────────────────────────────────
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Sayt sozlamalari'
        verbose_name_plural = 'Sayt sozlamalari'

    def __str__(self):
        return f'{self.site_name} sozlamalari'

    def save(self, *args, **kwargs):
        # Singleton: faqat 1 ta instance
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class HelpFAQ(models.Model):
    """
    Yordam sahifasi uchun savollar — admin paneldan boshqariladi.
    """
    ICON_CHOICES = [
        ('server', 'Server'),
        ('credit_card', 'To\'lov'),
        ('shield', 'Xavfsizlik'),
        ('message', 'Xabar'),
        ('help', 'Yordam'),
        ('gamepad', 'O\'yin'),
        ('trophy', 'Mukofot'),
        ('users', 'Foydalanuvchilar'),
    ]

    question = models.CharField(max_length=300, verbose_name='Savol')
    answer = models.TextField(verbose_name='Javob')
    icon = models.CharField(
        max_length=20, choices=ICON_CHOICES, default='help',
        verbose_name='Ikonka'
    )
    order = models.IntegerField(default=0, verbose_name='Tartib')
    is_active = models.BooleanField(default=True, verbose_name='Faol')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'FAQ savol'
        verbose_name_plural = 'FAQ savollar'
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.question
