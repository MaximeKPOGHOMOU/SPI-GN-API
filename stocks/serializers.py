from rest_framework import serializers
from .models import MouvementStock

class MouvementStockSerializer(serializers.ModelSerializer):
    produit_nom = serializers.CharField(source='produit.nom', read_only=True)

    class Meta:
        model = MouvementStock
        fields = ['id', 'produit', 'produit_nom', 'type_mouvement', 'quantite', 'date_mouvement']
