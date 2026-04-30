# users/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели пользователя.
    Сериализует основные поля пользователя включая кастомное поле role.
    """
    
    role_display = serializers.CharField(
        source='get_role_display',
        read_only=True,
        help_text='Читаемое представление роли'
    )
    
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'role',
            'role_display',
            'date_joined',
            'is_active'
        ]
        read_only_fields = [
            'id',
            'date_joined',
            'role_display'
        ]


class UserDetailSerializer(UserSerializer):
    """
    Расширенный сериализатор с дополнительной информацией о пользователе.
    Используется для получения полной информации о конкретном пользователе.
    """
    
    is_admin = serializers.SerializerMethodField()
    
    class Meta(UserSerializer.Meta):
        fields = UserSerializer.Meta.fields + ['is_admin', 'last_login']
    
    def get_is_admin(self, obj):
        """Возвращает True если пользователь администратор"""
        return obj.is_admin()