from django.db import models


class DailyQuote(models.Model):
    """
    Model to store daily quotes that are context-aware based on user state.
    """

    QUOTE_TYPES = [
        ('NORMAL', 'Normal'),
        ('PERIOD', 'Period'),
    ]

    text = models.TextField(help_text="The quote text")
    reference = models.CharField(max_length=255, blank=True, null=True, help_text="Reference e.g., Quran 2:286")
    type = models.CharField(max_length=20, choices=QUOTE_TYPES, default='NORMAL')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Daily Quote'
        verbose_name_plural = 'Daily Quotes'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.text[:50]}... ({self.type})"
