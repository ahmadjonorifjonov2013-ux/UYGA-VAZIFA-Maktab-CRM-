from rest_framework.permissions import BasePermission , SAFE_METHODS


def role_of(user):
    if not user or not user.is_authenticated:
        return None
    if user.profile:
        return user.profile.role
    return None

class IsAdminRole(BasePermission):
    message = 'Bu amalni faqat diroktr bajara oladi.'
    def has_permission(self, request, view):
        return role_of(request.user) == 'admin'

class IsAdminOrReadOnly(BasePermission):
    message = "Ma'lumotni faqat direktor o'zgartiradi."
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return role_of(request.user) == 'admin'

class IsTeacherRole(BasePermission):
    message = "Bu amalni faqat o'qituvchi bajara oladi."
    def has_permission(self, request, view):
        return role_of(request.user) == 'teacher'    

class IsGradeOwnerOrAdmin(BasePermission):
    message = ('Bahoni faqat uni qoygan oqiyuvchi yoki direktor ozgartiradi')
    def has_object_permission(self, request, view, obj):
        role = role_of(request.user)
        if role == 'admin':
            return True
        if request.method in SAFE_METHODS:
            return obj.student == request.user or obj.teacher == request.user
        return obj.teacher == request.user
