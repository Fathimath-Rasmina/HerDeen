from rest_framework import serializers
from .models import ReflectionLog


class ReflectionLogSerializer(serializers.ModelSerializer):
    """Serializer for ReflectionLog model."""

    class Meta:
        model = ReflectionLog
        fields = ('id', 'user', 'input_text', 'ai_response', 'created_at')
        read_only_fields = ('id', 'user', 'ai_response', 'created_at')


class ReflectionCreateSerializer(serializers.Serializer):
    """Serializer for creating a reflection."""

    input_text = serializers.CharField(max_length=5000, min_length=1)
