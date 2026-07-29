from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Grade, Group, Subject
from .permissions import IsAdminOrReadOnly, IsGradeOwnerOrAdmin, role_of
from .serializers import GradeSerializer, GroupSerializer, SubjectSerializer

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes =[IsAuthenticated,IsAdminOrReadOnly]

class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = [IsAuthenticated,IsAdminOrReadOnly]

class GradeViewSet(viewsets.ModelViewSet):
    serializer_class = GradeSerializer
    permission_classes =[IsAuthenticated,IsAdminOrReadOnly]

    def get_queryset(self):
        user =self.request.user
        role = role_of(user)
        if role =='admin':
            return Grade.objects.all()
        if role == 'teacher':
            return Grade.objects.filter(teacher=user)
        return Grade.objects.filter(student=user)

    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)