# users/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model

from .serializers import UserSerializer, UserDetailSerializer
from .permissions import IsAdmin, IsAdminOrReadOnly

User = get_user_model()


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet для работы с пользователями.
    Предоставляет список пользователей и детали конкретного пользователя.
    
    Доступные действия:
    - GET /api/users/ - список всех пользователей (только для admin)
    - GET /api/users/{id}/ - детали пользователя
    - GET /api/users/getuser/ - альтернативный эндпоинт для списка пользователей
    """
    
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get_serializer_class(self):
        """
        Выбирает сериализатор в зависимости от типа запроса.
        Для деталей пользователя используется расширенный сериализатор.
        """
        if self.action == 'retrieve':
            return UserDetailSerializer
        return UserSerializer
    
    def list(self, request, *args, **kwargs):
        """
        Переопределяет метод list для отправки дополнительной информации.
        Возвращает список всех пользователей только для администраторов.
        """
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        
        return Response({
            'status': 'success',
            'count': queryset.count(),
            'data': serializer.data
        })
    
    @action(
        detail=False,
        methods=['get'],
        permission_classes=[IsAuthenticated, IsAdmin],
        url_path='getuser'
    )
    def getuser(self, request):
        """
        Кастомный эндпоинт для получения списка всех пользователей.
        Доступен только для администраторов.
        
        Маршрут: GET /api/users/getuser/
        """
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        
        return Response({
            'status': 'success',
            'message': f'Получено {queryset.count()} пользователей',
            'count': queryset.count(),
            'users': serializer.data
        }, status=status.HTTP_200_OK)
    
    @action(
        detail=False,
        methods=['get'],
        permission_classes=[IsAuthenticated],
        url_path='me'
    )
    def current_user(self, request):
        """
        Эндпоинт для получения информации о текущем пользователе.
        Доступен для всех аутентифицированных пользователей.
        
        Маршрут: GET /api/users/me/
        """
        serializer = UserDetailSerializer(request.user)
        return Response({
            'status': 'success',
            'data': serializer.data
        })
    
    @action(
        detail=True,
        methods=['get'],
        permission_classes=[IsAuthenticated, IsAdminOrReadOnly]
    )
    def detail(self, request, pk=None):
        """
        Получение детальной информации о пользователе.
        Администраторы видят полную информацию, 
        обычные пользователи видят информацию только о себе.
        """
        user = self.get_object()
        
        if request.user.role != 'admin' and request.user != user:
            return Response(
                {'error': 'Вы можете просматривать только свой профиль'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = UserDetailSerializer(user)
        return Response({
            'status': 'success',
            'data': serializer.data
        })