from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .serializers import CustomUserSerializer, CustomUserCreateSerializer

User = get_user_model()


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Custom token serializer that accepts email instead of username."""

    username_field = User.USERNAME_FIELD

    def validate(self, attrs):
        # If email is provided, get the user and use its username
        email = attrs.get('email')
        if email:
            try:
                user = User.objects.get(email=email)
                attrs['email'] = user.get_username()  # Replace with username for parent validation
            except User.DoesNotExist:
                pass

        return super().validate(attrs)


class CustomTokenObtainPairView(TokenObtainPairView):
    """Custom token view that accepts email or username."""
    serializer_class = CustomTokenObtainPairSerializer


class UserViewSet(viewsets.ModelViewSet):
    """ViewSet for user management."""

    queryset = User.objects.all()
    serializer_class = CustomUserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Return current user."""
        return User.objects.filter(pk=self.request.user.pk)

    def get_permissions(self):
        """Allow unauthenticated registration."""
        if self.action == 'create':
            return [AllowAny()]
        return [IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        """Register a new user."""
        serializer = CustomUserCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(CustomUserSerializer(user).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def profile(self, request):
        """Get current user profile."""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)

    @action(detail=False, methods=['patch'], permission_classes=[IsAuthenticated])
    def toggle_period(self, request):
        """Toggle period mode for current user."""
        user = request.user
        user.is_period_mode = not user.is_period_mode
        user.save()
        serializer = self.get_serializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)
