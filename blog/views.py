
from rest_framework import viewsets, permissions
from .models import Category, Post, Comment
from .serializers import (
    CategorySerializer,
    PostSerializer,
    CommentSerializer,
)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class PostViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Post.objects.filter(
        status='published'
    ).order_by('-published_at')
    serializer_class = PostSerializer
    permission_classes = [permissions.AllowAny]

    filterset_fields = ['category', 'trek']
    search_fields = ['title', 'excerpt', 'body']
    ordering_fields = ['published_at', 'title']


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer

    def get_queryset(self):
        return Comment.objects.filter(
            post_id=self.kwargs['post_pk'],
            is_approved=True
        ).select_related('user', 'post')

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user,
            post_id=self.kwargs['post_pk']
        )
