from rest_framework.routers import DefaultRouter
from .views import RegistreViewSet

router = DefaultRouter()
router.register(r'', RegistreViewSet, basename='registre')

urlpatterns = router.urls
