from rest_framework import serializers
from .models import Profile


class ProfileSerializer(serializers.ModelSerializer):
    email = serializers.ReadOnlyField(source="user.email")
    first_name = serializers.ReadOnlyField(source="user.first_name")
    last_name = serializers.ReadOnlyField(source="user.last_name")
    fullname = serializers.ReadOnlyField(source="user.fullname")

    class Meta:
        model = Profile
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "fullname",
            "bio",
            "age",
            "gender",
            "phone",
            "address",
            "country",
            "is_salesperson",
            "is_moderator",
            "user",
        ]


class UpdateProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = [
            "id",
            "bio",
            "age",
            "gender",
            "phone",
            "address",
            "country",
            "is_moderator",
            "is_salesperson",
            "user",
        ]
        read_only_fields = [
            "pkid",
            "id",
            "user",
            "is_moderator",
            "is_salesperson",
            "created_at",
            "updated_at",
        ]
