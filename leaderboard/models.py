from django.db import models
from django.conf import settings

class PlayerStats(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='stats')
    kills = models.IntegerField(default=0)
    deaths = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    headshot_percentage = models.FloatField(default=0.0)
    play_time_hours = models.FloatField(default=0.0)
    rating = models.FloatField(default=0.0)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def kd_ratio(self):
        if self.deaths == 0:
            return self.kills
        return round(self.kills / self.deaths, 2)

    def __str__(self):
        return f"{self.user.username} stats"

    class Meta:
        verbose_name = 'O\'yinchi statistikasi'
        verbose_name_plural = 'O\'yinchilar statistikasi'
        ordering = ['-rating']
