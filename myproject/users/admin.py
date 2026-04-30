# users/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model

User = get_user_model()


class CustomUserAdmin(UserAdmin):
    """
    Кастомный админ-класс для управления пользователями.
    Наследует функциональность стандартного UserAdmin и добавляет поле role.
    """
    
    # Поля, отображаемые в списке пользователей
    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'role',
        'is_active',
        'date_joined'
    )
    
    # Поля для фильтрации в правой панели
    list_filter = (
        'role',
        'is_active',
        'is_staff',
        'is_superuser',
        'date_joined'
    )
    
    # Поля для поиска
    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name'
    )
    
    # Упорядочивание по умолчанию
    ordering = ('-date_joined',)
    
    # Структура формы при редактировании пользователя
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Личная информация', {
            'fields': ('first_name', 'last_name', 'email')
        }),
        ('Роль и права доступа', {
            'fields': ('role', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ('collapse',)
        }),
        ('Важные даты', {
            'fields': ('last_login', 'date_joined'),
            'classes': ('collapse',)
        }),
    )
    
    # Структура формы при создании пользователя
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'email', 'role'),
        }),
    )
    
    readonly_fields = ('date_joined', 'last_login')


# Регистрация кастомной модели пользователя в админ-панели
admin.site.register(User, CustomUserAdmin)