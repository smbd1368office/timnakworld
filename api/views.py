from rest_framework import viewsets

from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    filterset_fields = ["completed"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "updated_at", "title", "completed"]
