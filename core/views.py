from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import DailyQuote
from .serializers import DailyQuoteSerializer


class QuoteViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for daily quotes."""

    queryset = DailyQuote.objects.all()
    serializer_class = DailyQuoteSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def today(self, request):
        """Get today's quote based on user's period mode."""
        quote_type = 'PERIOD' if request.user.is_period_mode else 'NORMAL'

        # Try to get a random quote of the appropriate type
        quote = DailyQuote.objects.filter(type=quote_type).order_by('?').first()

        if not quote:
            # Fallback to any quote
            quote = DailyQuote.objects.order_by('?').first()

        if not quote:
            return Response(
                {'detail': 'No quotes available'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = self.get_serializer(quote)
        return Response(serializer.data)
