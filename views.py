# Loyiha: DRF Custom Permissions (Mentor / Student Rollar API)
# Muallif: Eshamatov Bektursun Jasur o‘g‘li (1004-guruh, 10-sinf)

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .permissions import IsMentorOrReadOnly, IsOwnerOrAdmin

class CourseLessonViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsMentorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class StudentSubmissionViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
