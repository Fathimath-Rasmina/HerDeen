from rest_framework import serializers
from .models import PrayerLog


class PrayerLogSerializer(serializers.ModelSerializer):
    """Serializer for PrayerLog model."""

    summary = serializers.SerializerMethodField()

    class Meta:
        model = PrayerLog
        fields = ('id', 'user', 'date', 'fajr', 'dhuhr', 'asr', 'maghrib', 'isha', 'summary', 'created_at')
        read_only_fields = ('id', 'user', 'created_at')

    def get_summary(self, obj):
        """Return prayer summary."""
        return obj.get_summary()


class PrayerUpdateSerializer(serializers.Serializer):
    """Serializer for updating prayer status."""

    date = serializers.DateField()
    prayer_name = serializers.ChoiceField(choices=['fajr', 'dhuhr', 'asr', 'maghrib', 'isha'])
    status = serializers.ChoiceField(choices=['DONE', 'MISSED', 'LATE', 'PENDING'])
