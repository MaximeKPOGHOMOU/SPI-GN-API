from rest_framework import serializers
from .models import Registre

class RegistreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registre
        fields = '__all__'
