import requests
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.conf import settings
import logging

from .models import ReflectionLog
from .serializers import ReflectionLogSerializer, ReflectionCreateSerializer

logger = logging.getLogger(__name__)


def get_ai_response(user_input):
    """
    Get AI response for user's reflection input.
    Uses OpenAI API or similar service.
    """
    try:
        if not settings.AI_API_KEY:
            # Return a default compassionate response if no API key
            return "Thank you for sharing. Remember that self-reflection is a beautiful practice. Take time to connect with your inner peace."

        headers = {
            'Authorization': f'Bearer {settings.AI_API_KEY}',
            'Content-Type': 'application/json'
        }

        prompt = f"""You are a gentle and compassionate Islamic counselor helping a woman with her spiritual journey.

User's reflection: {user_input}

Please provide:
1. A compassionate acknowledgment of their feelings
2. Islamic guidance relevant to their reflection
3. Actionable steps for improvement

Keep your response warm, non-judgmental, and supportive. Maximum 300 words."""

        payload = {
            'model': 'gpt-3.5-turbo',
            'messages': [
                {
                    'role': 'system',
                    'content': 'You are a gentle Islamic counselor'
                },
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            'temperature': 0.7,
            'max_tokens': 500
        }

        response = requests.post(
            settings.AI_API_ENDPOINT,
            json=payload,
            headers=headers,
            timeout=30
        )

        if response.status_code == 200:
            return response.json()['choices'][0]['message']['content']
        else:
            logger.error(f"AI API error: {response.status_code}")
            return "I'm here to listen. Please know that your journey matters."

    except Exception as e:
        logger.error(f"Error getting AI response: {str(e)}")
        return "Thank you for sharing. Remember to be kind to yourself on this journey."


class ReflectionLogViewSet(viewsets.ModelViewSet):
    """ViewSet for reflection logs."""

    serializer_class = ReflectionLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Return reflections for current user."""
        return ReflectionLog.objects.filter(user=self.request.user)

    @action(detail=False, methods=['post'])
    def create_reflection(self, request):
        """Create a reflection entry and get AI response."""
        serializer = ReflectionCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        input_text = serializer.validated_data['input_text']
        ai_response = get_ai_response(input_text)

        reflection = ReflectionLog.objects.create(
            user=request.user,
            input_text=input_text,
            ai_response=ai_response
        )

        output_serializer = ReflectionLogSerializer(reflection)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'])
    def history(self, request):
        """Get user's reflection history."""
        reflections = self.get_queryset().order_by('-created_at')[:20]
        serializer = self.get_serializer(reflections, many=True)
        return Response(serializer.data)
