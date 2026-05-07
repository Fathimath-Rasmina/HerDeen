from django.db import models
from django.conf import settings


class ReflectionLog(models.Model):
    """
    Model to store user's reflection entries and AI responses.
    """

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reflections')
    input_text = models.TextField(help_text="User's reflection input")
    ai_response = models.TextField(null=True, blank=True, help_text="AI-generated response")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Reflection Log'
        verbose_name_plural = 'Reflection Logs'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.email} - {self.created_at.date()}"
