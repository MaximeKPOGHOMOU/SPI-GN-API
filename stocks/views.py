from rest_framework import viewsets
from .models import MouvementStock
from .serializers import MouvementStockSerializer

class MouvementStockViewSet(viewsets.ModelViewSet):
    queryset = MouvementStock.objects.all().order_by('-date_mouvement')
    serializer_class = MouvementStockSerializer
