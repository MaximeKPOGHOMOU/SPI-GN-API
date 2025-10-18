from django.db import models
from clients.models import Client

class Site(models.Model):
    nom = models.CharField(max_length=100)
    adresse = models.TextField()
    client = models.ForeignKey(Client, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nom} ({self.client.nom})"
