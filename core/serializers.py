from rest_framework import serializers
from .models import DailyQuote


class DailyQuoteSerializer(serializers.ModelSerializer):
    """Serializer for DailyQuote model."""

    class Meta:
        model = DailyQuote
        fields = ('id', 'text', 'reference', 'type', 'created_at')
        read_only_fields = ('id', 'created_at')
