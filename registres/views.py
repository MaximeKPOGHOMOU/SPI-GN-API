from rest_framework import viewsets
from .models import Registre
from .serializers import RegistreSerializer

class RegistreViewSet(viewsets.ModelViewSet):
    queryset = Registre.objects.all()
    serializer_class = RegistreSerializer
