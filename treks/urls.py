
from rest_framework_nested import routers
from .views import TrekViewSet, ReviewViewSet

router = routers.SimpleRouter()
router.register(r'treks', TrekViewSet, basename='trek')

trek_router = routers.NestedSimpleRouter(
    router, r'treks', lookup='trek'
)
trek_router.register(
    r'reviews',
    ReviewViewSet,
    basename='trek-reviews'
)

urlpatterns = router.urls + trek_router.urls
