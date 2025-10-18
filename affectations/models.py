from django.db import models
from personnels.models import Personnel
from sites.models import Site

class Affectation(models.Model):
    personnel = models.ForeignKey(Personnel, on_delete=models.CASCADE)
    site = models.ForeignKey(Site, on_delete=models.CASCADE)
    date_debut = models.DateField()
    date_fin = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.personnel} -> {self.site}"
