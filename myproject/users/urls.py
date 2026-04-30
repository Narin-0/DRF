# users/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet

# Создание маршрутизатора для ViewSet
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    path('api/', include(router.urls)),
]

"""
Доступные эндпоинты:
- GET /api/users/ - список всех пользователей (только для admin)
- GET /api/users/{id}/ - детали пользователя с id
- GET /api/users/getuser/ - альтернативный эндпоинт для списка пользователей (только для admin)
- GET /api/users/me/ - информация о текущем пользователе
- GET /api/users/{id}/detail/ - детали пользователя
"""