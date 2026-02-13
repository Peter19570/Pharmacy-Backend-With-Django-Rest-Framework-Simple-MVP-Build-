from rest_framework.permissions import BasePermission


class IsSalesPerson(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user.is_authenticated and request.user.profile.is_salesperson
        )


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user.is_authenticated and request.user.is_admin)
