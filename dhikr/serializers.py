from rest_framework import serializers
from .models import DhikrLog


class DhikrLogSerializer(serializers.ModelSerializer):
    """Serializer for DhikrLog model."""

    class Meta:
        model = DhikrLog
        fields = ('id', 'user', 'date', 'count', 'created_at')
        read_only_fields = ('id', 'user', 'created_at')


class DhikrUpdateSerializer(serializers.Serializer):
    """Serializer for updating dhikr count."""

    date = serializers.DateField()
    count = serializers.IntegerField(min_value=0)
