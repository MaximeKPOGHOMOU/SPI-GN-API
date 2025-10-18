from rest_framework import routers
from .views import ProduitViewSet

router = routers.DefaultRouter()
router.register(r'', ProduitViewSet, basename='produits')

urlpatterns = router.urls
