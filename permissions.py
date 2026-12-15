# Loyiha: DRF Custom Permissions (Mentor / Student Rollar API)
# Muallif: Eshamatov Bektursun Jasur o‘g‘li (1004-guruh, 10-sinf)

from rest_framework import permissions

class IsMentorOrReadOnly(permissions.BasePermission):
    """Faqat mentor (is_staff) o'zgartira oladi, qolganlar faqat o'qiydi."""
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)

class IsOwnerOrAdmin(permissions.BasePermission):
    """Obyektni faqat egasi yoki admin tahrirlay oladi."""
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user.is_superuser or getattr(obj, "owner_id", None) == request.user.id)
