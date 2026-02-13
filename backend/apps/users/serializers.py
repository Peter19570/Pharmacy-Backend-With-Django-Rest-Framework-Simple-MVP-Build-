from rest_framework import serializers
from djoser.serializers import UserCreateSerializer, UserSerializer
from .models import User


class UserSerializer(serializers.ModelSerializer):
    is_moderator = serializers.ReadOnlyField(source="profile.is_moderator")
    is_salesperson = serializers.ReadOnlyField(source="profile.is_salesperson")

    class Meta:
        model = User
        fields = ["id", "fullname", "is_admin", "is_moderator" "is_salesperson"]


class CreateUserSerializer(UserCreateSerializer):
    password = serializers.CharField(write_only=True)

    class Meta(UserCreateSerializer):
        model = User
        fields = ["email", "password", "first_name", "last_name"]
