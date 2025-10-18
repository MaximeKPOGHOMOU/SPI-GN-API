from rest_framework.routers import DefaultRouter
from .views import PersonnelViewSet

router = DefaultRouter()
router.register(r'', PersonnelViewSet)  # route racine /api/personnels/

urlpatterns = router.urls
