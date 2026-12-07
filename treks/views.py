
from rest_framework import viewsets, permissions
from .models import Trek, Review
from .serializers import TrekSerializer, ReviewSerializer


class TrekViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Trek.objects.all().order_by('-created_at')
    serializer_class = TrekSerializer
    permission_classes = [permissions.AllowAny]

    filterset_fields = ['region', 'difficulty']
    search_fields = ['name', 'region', 'description']
    ordering_fields = ['name', 'duration_days', 'max_altitude_m']


class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        return Review.objects.filter(
            trek_id=self.kwargs['trek_pk']
        ).select_related('user', 'trek')

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user,
            trek_id=self.kwargs['trek_pk']
        )

    def get_serializer_context(self):
        return super().get_serializer_context()
