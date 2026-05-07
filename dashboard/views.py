from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from datetime import date, timedelta

from prayers.models import PrayerLog
from dhikr.models import DhikrLog
from reflection.models import ReflectionLog


class DashboardViewSet(viewsets.ViewSet):
    """ViewSet for dashboard aggregation."""

    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Get dashboard summary with aggregated data."""
        today = date.today()
        user = request.user

        # Get today's prayer log
        prayer_log = PrayerLog.objects.filter(user=user, date=today).first()
        prayer_summary = {
            'period_mode': user.is_period_mode,
            'prayer_status': None
        }

        if prayer_log and not user.is_period_mode:
            prayer_summary['prayer_status'] = {
                'fajr': prayer_log.fajr,
                'dhuhr': prayer_log.dhuhr,
                'asr': prayer_log.asr,
                'maghrib': prayer_log.maghrib,
                'isha': prayer_log.isha,
                'summary': prayer_log.get_summary()
            }

        # Get today's dhikr
        dhikr_log = DhikrLog.objects.filter(user=user, date=today).first()
        dhikr_count = dhikr_log.count if dhikr_log else 0

        # Get recent reflections
        recent_reflections = ReflectionLog.objects.filter(user=user).order_by('-created_at')[:5]
        reflections_data = [
            {
                'id': r.id,
                'input_text': r.input_text[:100] + '...' if len(r.input_text) > 100 else r.input_text,
                'created_at': r.created_at,
            }
            for r in recent_reflections
        ]

        # Calculate weekly stats
        week_ago = today - timedelta(days=7)
        week_prayers = PrayerLog.objects.filter(user=user, date__gte=week_ago)
        week_dhikr = DhikrLog.objects.filter(user=user, date__gte=week_ago)

        prayer_completion_rate = 0
        if week_prayers.exists():
            total_prayers = week_prayers.count() * 5  # 5 prayers per day
            completed_prayers = sum(
                p.get_summary()['done'] for p in week_prayers
            )
            prayer_completion_rate = round((completed_prayers / total_prayers * 100), 1)

        total_dhikr_week = sum(d.count for d in week_dhikr)

        dashboard = {
            'user': {
                'email': user.email,
                'is_period_mode': user.is_period_mode,
            },
            'today': {
                'prayers': prayer_summary,
                'dhikr_count': dhikr_count,
            },
            'weekly_stats': {
                'prayer_completion_rate': prayer_completion_rate,
                'total_dhikr': total_dhikr_week,
                'reflection_count': ReflectionLog.objects.filter(
                    user=user, created_at__gte=week_ago
                ).count(),
            },
            'recent_reflections': reflections_data,
        }

        return Response(dashboard, status=status.HTTP_200_OK)
