from rest_framework.permissions import BasePermission


class IsNotBlocked(BasePermission):
    message = "Hisobingiz bloklangan. API dan foydalana olmaysiz"

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return True
        if request.user.profile:
            return not request.user.profile.is_blocked
        return True