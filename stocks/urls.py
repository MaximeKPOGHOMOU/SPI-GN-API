from rest_framework import routers
from .views import MouvementStockViewSet

router = routers.DefaultRouter()
router.register(r'', MouvementStockViewSet, basename='mouvementstock')

urlpatterns = router.urls
