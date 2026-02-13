from rest_framework.response import Response
from rest_framework import generics, permissions
from .models import Profile
from .serializers import ProfileSerializer, UpdateProfileSerializer


class ProfileView(generics.ListAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Profile.objects.filter(user=self.request.user, user__is_active=True)


class UpdateProfileView(generics.UpdateAPIView):
    serializer_class = UpdateProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = "id"

    def get_queryset(self):
        return Profile.objects.filter(user=self.request.user, user__is_active=True)
