from django.db import models
from django.conf import settings


class PrayerLog(models.Model):
    """
    Model to track user's daily prayer status.
    """

    PRAYER_STATUS = [
        ('DONE', 'Completed'),
        ('MISSED', 'Missed'),
        ('LATE', 'Late'),
        ('PENDING', 'Pending'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='prayer_logs')
    date = models.DateField(help_text="Date of the prayer log")
    fajr = models.CharField(max_length=20, choices=PRAYER_STATUS, default='PENDING')
    dhuhr = models.CharField(max_length=20, choices=PRAYER_STATUS, default='PENDING')
    asr = models.CharField(max_length=20, choices=PRAYER_STATUS, default='PENDING')
    maghrib = models.CharField(max_length=20, choices=PRAYER_STATUS, default='PENDING')
    isha = models.CharField(max_length=20, choices=PRAYER_STATUS, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Prayer Log'
        verbose_name_plural = 'Prayer Logs'
        unique_together = ['user', 'date']
        ordering = ['-date']

    def __str__(self):
        return f"{self.user.email} - {self.date}"

    def get_summary(self):
        """Return count of prayers by status."""
        prayers = [self.fajr, self.dhuhr, self.asr, self.maghrib, self.isha]
        return {
            'total': len(prayers),
            'done': prayers.count('DONE'),
            'missed': prayers.count('MISSED'),
            'late': prayers.count('LATE'),
            'pending': prayers.count('PENDING'),
        }
