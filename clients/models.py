import datetime
from django.db import models

# Create your models here.

class Client(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    adresse = models.TextField(blank=True, null=True)
    date_creation = models.DateField(default=datetime.date.today)


    def __str__(self):
        return f"{self.nom} {self.prenom}"


