# Django REST API с системой управления ролями пользователей

[![Django](https://img.shields.io/badge/Django-4.2-green.svg)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/DRF-3.14-blue.svg)](https://www.django-rest-framework.org/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📚 Описание проекта

Полнофункциональный Django REST Framework проект, демонстрирующий:

- ✅ **Кастомная модель пользователя** с полем `role` (admin/user)
- ✅ **REST API эндпоинты** для управления пользователями
- ✅ **Система разрешений** на основе ролей (Role-Based Access Control)
- ✅ **Аутентификация и авторизация** с использованием Session и Token
- ✅ **Документированный код** с примерами использования
- ✅ **Готовая структура** для расширения функциональности

---

## 🚀 Быстрый старт

### Предварительные требования

- Python 3.8+
- pip (менеджер пакетов Python)
- Git (опционально)

### Установка за 5 минут

```bash
# 1. Создать виртуальное окружение
python3 -m venv venv

# 2. Активировать окружение
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows

# 3. Установить зависимости
pip install Django==4.2.0 djangorestframework==3.14.0

# 4. Создать Django проект и приложение
django-admin startproject myproject
cd myproject
python manage.py startapp users

# 5. Скопировать файлы из этого проекта в соответствующие директории

# 6. Инициализировать БД
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

# 7. Запустить сервер
python manage.py runserver
```

Сервер будет доступен по адресу: **http://localhost:8000**

---

## 📖 Документация

### Структура проекта

```
myproject/
├── manage.py
├── requirements.txt              # Зависимости проекта
├── myproject/
│   ├── settings.py              # Конфигурация Django + DRF
│   ├── urls.py                  # Главные маршруты проекта
│   └── ...
└── users/
    ├── models.py                # Кастомная модель пользователя
    ├── serializers.py           # Сериализаторы для API
    ├── views.py                 # REST API представления (ViewSet)
    ├── permissions.py           # Кастомные классы разрешений
    ├── urls.py                  # Маршруты для приложения users
    ├── admin.py                 # Регистрация моделей в админ-панели
    └── ...
```

### Основные компоненты

#### 1. Модель пользователя (models.py)

```python
class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Администратор'),
        ('user', 'Пользователь'),
    ]
    
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='user'
    )
```

#### 2. Разрешения (permissions.py)

```python
class IsAdmin(permissions.BasePermission):
    """
    Разрешение только для администраторов
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role == 'admin'
        )
```

#### 3. Представления (views.py)

```python
class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
    
    @action(detail=False, methods=['get'])
    def getuser(self, request):
        """Получить список всех пользователей (только для admin)"""
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({'status': 'success', 'users': serializer.data})
```

---

## 🌐 API Эндпоинты

| Метод | Эндпоинт | Описание | Требует | Статус |
|-------|----------|---------|---------|--------|
| GET | `/api/users/` | Список всех пользователей | IsAuthenticated, IsAdmin | 200/403 |
| GET | `/api/users/{id}/` | Информация о пользователе | IsAuthenticated, IsAdmin | 200/404 |
| GET | `/api/users/getuser/` | Список (кастомный эндпоинт) | IsAuthenticated, IsAdmin | 200/403 |
| GET | `/api/users/me/` | Текущий пользователь | IsAuthenticated | 200/401 |
| POST | `/api-auth/login/` | Вход в систему | - | 200/400 |
| GET | `/api-auth/logout/` | Выход из системы | IsAuthenticated | 200 |

---

## 🧪 Тестирование

### Способ 1: Через браузер

1. Откройте http://localhost:8000/api/users/
2. Введите учетные данные администратора
3. Вы увидите JSON список пользователей

### Способ 2: Через Postman

#### Вход в систему

```
Метод: POST
URL: http://localhost:8000/api-auth/login/

Body (JSON):
{
    "username": "admin",
    "password": "admin123"
}
```

#### Получение списка пользователей

```
Метод: GET
URL: http://localhost:8000/api/users/

Ответ (200):
{
    "status": "success",
    "count": 1,
    "data": [
        {
            "id": 1,
            "username": "admin",
            "role": "admin",
            "role_display": "Администратор",
            ...
        }
    ]
}
```

#### Тест запрета доступа

Создайте обычного пользователя и попробуйте обратиться к /api/users/ от его имени:

```
Ответ (403):
{
    "detail": "Доступ запрещен. Только администраторы могут выполнить это действие."
}
```

### Способ 3: Через Python

```python
import requests

# Вход
session = requests.Session()
session.post('http://localhost:8000/api-auth/login/', data={
    'username': 'admin',
    'password': 'admin123'
})

# Получить список пользователей
response = session.get('http://localhost:8000/api/users/')
print(response.json())
```

### Способ 4: Автоматическое тестирование

```bash
pip install requests
python test_api.py
```

---

## 🔐 Система разрешений

### Проверка доступа

```
Запрос → Аутентификация → Разрешения → Выполнение → Ответ

1. АУТЕНТИФИКАЦИЯ
   ├─ SessionAuthentication (из cookie)
   ├─ TokenAuthentication (из Headers)
   └─ request.user = User object

2. РАЗРЕШЕНИЯ
   ├─ IsAuthenticated (пользователь залогинен?)
   ├─ IsAdmin (role == 'admin'?)
   └─ Если все ОК → выполнить операцию

3. ВЫПОЛНЕНИЕ
   └─ Выполнить бизнес-логику

4. ОТВЕТ
   ├─ 200 OK (успех)
   ├─ 403 Forbidden (недостаточно прав)
   └─ 401 Unauthorized (не аутентифицирован)
```

### Примеры

#### Администратор обращается к /api/users/

```
✓ Аутентификация: успешно (найден токен)
✓ IsAuthenticated: успешно (пользователь залогинен)
✓ IsAdmin: успешно (role == 'admin')
→ HTTP 200 OK с списком пользователей
```

#### Обычный пользователь обращается к /api/users/

```
✓ Аутентификация: успешно (найден токен)
✓ IsAuthenticated: успешно (пользователь залогинен)
✗ IsAdmin: ошибка (role == 'user')
→ HTTP 403 Forbidden
```

#### Неаутентифицированный пользователь

```
✗ Аутентификация: ошибка (не найден токен)
→ HTTP 401 Unauthorized
```

---

## 📝 Примеры использования

### Создание администратора

```bash
python manage.py createsuperuser
# Username: admin
# Email: admin@example.com
# Password: admin123
```

### Создание обычного пользователя через Django shell

```bash
python manage.py shell

from django.contrib.auth import get_user_model
User = get_user_model()

User.objects.create_user(
    username='user1',
    email='user@test.com',
    password='user123',
    role='user'
)
```

### Проверка прав доступа программно

```python
from django.contrib.auth import get_user_model
User = get_user_model()

admin = User.objects.get(username='admin')
print(admin.is_admin())  # True
print(admin.role)        # 'admin'

user = User.objects.get(username='user1')
print(user.is_admin())   # False
print(user.role)         # 'user'
```

---

## 🛠️ Конфигурация

### settings.py

Ключевые настройки:

```python
# Кастомная модель пользователя
AUTH_USER_MODEL = 'users.CustomUser'

# REST Framework конфигурация
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}
```

---

## 📚 Дополнительные ресурсы

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework Documentation](https://www.django-rest-framework.org/)
- [REST API Best Practices](https://restfulapi.net/)
- [HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

---

## 📖 Файлы в проекте

### Основные файлы кода

1. **models.py** - Определение модели CustomUser с полем role
2. **serializers.py** - Сериализаторы для преобразования моделей в JSON
3. **views.py** - ViewSet для обработки HTTP запросов
4. **permissions.py** - Кастомные классы разрешений на основе ролей
5. **urls.py** - Маршрутизация эндпоинтов
6. **admin.py** - Регистрация моделей в админ-панели

### Файлы документации

1. **БЫСТРЫЙ_СТАРТ.md** - Пошаговые инструкции для запуска за 5 минут
2. **ИНСТРУКЦИЯ.md** - Полная инструкция установки и тестирования
3. **АРХИТЕКТУРА.md** - Подробное описание архитектуры и компонентов
4. **README.md** - Этот файл (общая информация о проекте)

### Файлы для тестирования

1. **test_api.py** - Автоматизированные тесты API с использованием requests
2. **postman_collection.json** - Коллекция запросов для Postman

### Файлы конфигурации

1. **requirements.txt** - Зависимости проекта
2. **settings.py** - Конфигурация Django и DRF
3. **urls_main.py** - Главные маршруты проекта
4. **urls_users.py** - Маршруты приложения users

---

## 🎯 Возможные расширения

### 1. Добавление Token Authentication

```bash
pip install djangorestframework
# В settings.py INSTALLED_APPS добавить:
'rest_framework.authtoken',
```

### 2. Добавление CORS поддержки

```bash
pip install django-cors-headers
```

### 3. Добавление JWT аутентификации

```bash
pip install djangorestframework-simplejwt
```

### 4. Добавление документации API (Swagger/OpenAPI)

```bash
pip install drf-spectacular
```

### 5. Расширение модели пользователя

```python
class CustomUser(AbstractUser):
    role = models.CharField(...)
    phone = models.CharField(...)  # ← Новое поле
    bio = models.TextField(...)    # ← Новое поле
    avatar = models.ImageField(...) # ← Новое поле
```

---

## 🚀 Production развертывание

Перед выводом в production:

1. ✓ Измените `SECRET_KEY` в settings.py
2. ✓ Установите `DEBUG = False`
3. ✓ Настройте `ALLOWED_HOSTS`
4. ✓ Используйте переменные окружения для чувствительных данных
5. ✓ Настройте HTTPS и SSL сертификаты
6. ✓ Используйте производственную БД (PostgreSQL, MySQL)
7. ✓ Настройте Web сервер (Nginx, Apache)
8. ✓ Используйте WSGI сервер (Gunicorn, uWSGI)
9. ✓ Настройте Backup и Logging
10. ✓ Настройте мониторинг и алерты

---

## 📞 Команды для разработки

```bash
# Создать суперпользователя
python manage.py createsuperuser

# Вход в интерпретатор Python
python manage.py shell

# Создать миграции
python manage.py makemigrations

# Применить миграции
python manage.py migrate

# Запустить сервер разработки
python manage.py runserver

# Запустить тесты
python manage.py test

# Сбор статических файлов
python manage.py collectstatic

# Просмотр SQL для миграций
python manage.py sqlmigrate users 0001
```

---

## 🤝 Вклад в проект

Если вы хотите улучшить этот проект:

1. Fork репозиторий
2. Создайте ветку для вашей функции (`git checkout -b feature/AmazingFeature`)
3. Коммитьте изменения (`git commit -m 'Add some AmazingFeature'`)
4. Push в ветку (`git push origin feature/AmazingFeature`)
5. Откройте Pull Request

---

## 📄 Лицензия

Этот проект распространяется под лицензией MIT. See файл `LICENSE` для более подробной информации.

---

## 👨‍💻 Автор

Создано как учебный проект для демонстрации:
- Django и Django REST Framework
- Кастомных моделей пользователей
- Системы управления ролями (RBAC)
- Best practices в разработке REST API

---

## ✨ Благодарности

- Django Team за отличный framework
- DRF Team за мощный REST toolkit
- Сообщество Django за постоянную поддержку

---

## 💡 Советы и трюки

### Отладка

```python
# В views.py
import logging
logger = logging.getLogger('users.views')

def getuser(self, request):
    logger.info(f"User {request.user} accessed getuser endpoint")
    ...
```

### Кэширование

```python
from django.views.decorators.cache import cache_page

@cache_page(5 * 60)  # Кэш на 5 минут
def list(self, request):
    ...
```

### Оптимизация запросов

```python
# select_related для ForeignKey
queryset = User.objects.all().select_related('profile')

# prefetch_related для ManyToMany
queryset = User.objects.all().prefetch_related('groups')
```

---

## 🐛 Известные проблемы и их решение

### Проблема: ModuleNotFoundError: No module named 'rest_framework'

**Решение:** `pip install djangorestframework==3.14.0`

### Проблема: AUTH_USER_MODEL не найден

**Решение:** Убедитесь, что 'users' добавлено в INSTALLED_APPS и AUTH_USER_MODEL = 'users.CustomUser'

### Проблема: 401 при запросе к API

**Решение:** Убедитесь, что вы залогинены через /api-auth/login/

---

## 📊 Статистика проекта

- **Строк кода:** ~1500
- **Файлов:** 12
- **Документации страниц:** 4
- **API эндпоинтов:** 6
- **Примеров кода:** 20+

---

## 🎉 Заключение

Этот проект демонстрирует полный цикл разработки REST API на Django с использованием Django REST Framework. Все компоненты тщательно документированы и готовы к использованию в production.

**Удачи в разработке!** 🚀

---

**Последнее обновление:** Январь 2024
**Версия:** 1.0.0
