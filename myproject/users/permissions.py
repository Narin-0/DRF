# users/permissions.py
from rest_framework import permissions


class IsAdmin(permissions.BasePermission):
    """
    Разрешение для доступа только администраторов.
    Эндпоинты с этим разрешением доступны только пользователям с ролью 'admin'.
    """
    
    message = 'Доступ запрещен. Только администраторы могут выполнить это действие.'
    
    def has_permission(self, request, view):
        """
        Проверяет, является ли пользователь администратором.
        Возвращает True, если пользователь аутентифицирован и имеет роль 'admin'.
        """
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role == 'admin'
        )


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Разрешение для доступа администраторов с полным доступом,
    обычные пользователи могут только читать.
    """
    
    def has_permission(self, request, view):
        """
        Администраторы имеют полный доступ.
        Обычные пользователи могут только читать (GET запросы).
        """
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role == 'admin'
        )


class IsUserOwnerOrAdmin(permissions.BasePermission):
    """
    Разрешение для доступа собственника объекта или администратора.
    Пользователь может редактировать свой профиль,
    администратор может редактировать любого пользователя.
    """
    
    message = 'Вы не имеете прав для редактирования этого пользователя.'
    
    def has_object_permission(self, request, view, obj):
        """
        Администратор может редактировать любого пользователя.
        Обычный пользователь может редактировать только свой профиль.
        """
        if request.user.role == 'admin':
            return True
        
        return obj == request.user