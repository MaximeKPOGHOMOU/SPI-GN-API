from rest_framework import viewsets
from .models import Affectation
from .serializers import AffectationSerializer

class AffectationViewSet(viewsets.ModelViewSet):
    queryset = Affectation.objects.all()
    serializer_class = AffectationSerializer
