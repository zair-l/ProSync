from rest_framework import viewsets
from .models import Board, Task
from .serializers import BoardSerializer, TaskSerializer
from rest_framework.permissions import AllowAny

class BoardViewSet(viewsets.ModelViewSet):
    queryset = Board.objects.all()
    serializer_class = BoardSerializer
    permission_classes = [AllowAny]

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [AllowAny]
