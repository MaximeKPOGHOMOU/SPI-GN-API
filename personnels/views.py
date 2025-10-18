from django.shortcuts import render
from rest_framework import viewsets
from .models import Personnel
from .serializers import PersonnelSerializer

class PersonnelViewSet(viewsets.ModelViewSet):
    queryset = Personnel.objects.all()
    serializer_class = PersonnelSerializer


# Create your views here.
