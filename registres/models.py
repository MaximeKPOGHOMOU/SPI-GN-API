from django.db import models
from personnels.models import Personnel
from sites.models import Site
import datetime

class Registre(models.Model):
    site = models.ForeignKey(Site, on_delete=models.CASCADE)
    personnel = models.ForeignKey(Personnel, on_delete=models.CASCADE)
    description = models.TextField()
    date_creation = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self):
        return f"{self.site.nom} - {self.personnel.nom}"
