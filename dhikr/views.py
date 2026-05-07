from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from datetime import date
from .models import DhikrLog
from .serializers import DhikrLogSerializer, DhikrUpdateSerializer


class DhikrLogViewSet(viewsets.ModelViewSet):
    """ViewSet for dhikr logs."""

    serializer_class = DhikrLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Return dhikr logs for current user."""
        return DhikrLog.objects.filter(user=self.request.user)

    @action(detail=False, methods=['get'])
    def today(self, request):
        """Get today's dhikr log."""
        today = date.today()
        dhikr_log, created = DhikrLog.objects.get_or_create(
            user=request.user,
            date=today
        )
        serializer = self.get_serializer(dhikr_log)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def update_dhikr(self, request):
        """Update dhikr count."""
        serializer = DhikrUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        dhikr_log, _ = DhikrLog.objects.get_or_create(
            user=request.user,
            date=serializer.validated_data['date']
        )

        dhikr_log.count = serializer.validated_data['count']
        dhikr_log.save()

        return Response(
            DhikrLogSerializer(dhikr_log).data,
            status=status.HTTP_200_OK
        )
