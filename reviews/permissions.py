from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    يسمح فقط للأدمن بإضافة/تعديل/حذف الكتب
    بينما المستخدمين العاديين يقدرون يشوفون فقط
    """
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_staff


class IsReviewOwnerOrReadOnly(permissions.BasePermission):
    """
    يسمح فقط لصاحب التقييم بتعديله أو حذفه
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user
