from django.db import models
from produits.models import Produit

class MouvementStock(models.Model):
    TYPE_CHOICES = (
        ('entree', 'Entrée'),
        ('sortie', 'Sortie'),
    )

    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    type_mouvement = models.CharField(max_length=10, choices=TYPE_CHOICES)
    quantite = models.PositiveIntegerField()
    date_mouvement = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.produit.nom} - {self.type_mouvement} ({self.quantite})"


# Create your models here.
