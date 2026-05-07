from django.db import models
from django.conf import settings


class DhikrLog(models.Model):
    """
    Model to track user's daily dhikr (remembrance) count.
    """

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='dhikr_logs')
    date = models.DateField(help_text="Date of the dhikr log")
    count = models.IntegerField(default=0, help_text="Number of dhikr repetitions")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Dhikr Log'
        verbose_name_plural = 'Dhikr Logs'
        unique_together = ['user', 'date']
        ordering = ['-date']

    def __str__(self):
        return f"{self.user.email} - {self.date} ({self.count})"
