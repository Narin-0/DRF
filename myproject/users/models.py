# users/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    """
    Кастомная модель пользователя с расширенными возможностями.
    Наследует AbstractUser и добавляет поле role с выбором.
    """
    
    ROLE_CHOICES = [
        ('admin', 'Администратор'),
        ('user', 'Пользователь'),
    ]
    
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='user',
        help_text='Роль пользователя в системе'
    )
    
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ['-date_joined']
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    def is_admin(self):
        """Проверка, является ли пользователь администратором"""
        return self.role == 'admin'
    
    def is_user(self):
        """Проверка, является ли пользователь обычным пользователем"""
        return self.role == 'user'