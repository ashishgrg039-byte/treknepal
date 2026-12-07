
from rest_framework_nested import routers
from .views import CategoryViewSet, PostViewSet, CommentViewSet

router = routers.SimpleRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'posts', PostViewSet, basename='post')

post_router = routers.NestedSimpleRouter(
    router, r'posts', lookup='post'
)
post_router.register(
    r'comments',
    CommentViewSet,
    basename='post-comments'
)

urlpatterns = router.urls + post_router.urls
