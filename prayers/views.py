from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from datetime import date
from .models import PrayerLog
from .serializers import PrayerLogSerializer, PrayerUpdateSerializer


class PrayerLogViewSet(viewsets.ModelViewSet):
    """ViewSet for prayer logs."""

    serializer_class = PrayerLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Return prayer logs for current user."""
        return PrayerLog.objects.filter(user=self.request.user)

    @action(detail=False, methods=['get'])
    def today(self, request):
        """Get today's prayer log."""
        today = date.today()
        prayer_log, created = PrayerLog.objects.get_or_create(
            user=request.user,
            date=today
        )

        # Check if user is in period mode
        if request.user.is_period_mode:
            return Response(
                {
                    'detail': 'Prayer tracking is disabled during period mode',
                    'is_period_mode': True
                },
                status=status.HTTP_200_OK
            )

        serializer = self.get_serializer(prayer_log)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def update_prayer(self, request):
        """Update prayer status."""
        if request.user.is_period_mode:
            return Response(
                {'detail': 'Cannot update prayers during period mode'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = PrayerUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        prayer_log, _ = PrayerLog.objects.get_or_create(
            user=request.user,
            date=serializer.validated_data['date']
        )

        prayer_name = serializer.validated_data['prayer_name']
        status_value = serializer.validated_data['status']

        setattr(prayer_log, prayer_name, status_value)
        prayer_log.save()

        return Response(
            PrayerLogSerializer(prayer_log).data,
            status=status.HTTP_200_OK
        )
