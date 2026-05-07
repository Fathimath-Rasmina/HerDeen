from rest_framework import serializers
from djoser.serializers import UserCreateSerializer, UserSerializer
from django.contrib.auth import get_user_model

User = get_user_model()


class CustomUserCreateSerializer(UserCreateSerializer):
    """Serializer for user registration."""

    email = serializers.EmailField(required=True)

    class Meta(UserCreateSerializer.Meta):
        model = User
        fields = ('email', 'username', 'password')

    def create(self, validated_data):
        user = super().create(validated_data)
        user.email = validated_data['email']
        user.save()
        return user


class CustomUserSerializer(UserSerializer):
    """Serializer for user profile."""

    class Meta(UserSerializer.Meta):
        model = User
        fields = ('id', 'email', 'username', 'is_period_mode', 'created_at')
        read_only_fields = ('id', 'created_at')
