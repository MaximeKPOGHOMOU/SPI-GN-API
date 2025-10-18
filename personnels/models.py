from django.db import models

# Create your models here.

from django.db import models

class Personnel(models.Model):
    TYPE_CHOICES = (
        ('super_admin', 'Super Admin'),
        ('PDG', 'Président Directeur Général'),
        ('DGA', 'Directeur Général Adjoint'),
        ('comptable', 'Comptable'),
        ('superviseur_securite', 'Superviseur sécurité'),
        ('agent_securite', 'Agent sécurité'),
        ('incendie', 'Sécurité incendie'),
        ('logistique', 'Logistique'),
        ('informaticien', 'Responsable IT'),
        ('stagiaire', 'Stagiaire'),
    )

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    poste = models.CharField(max_length=50, blank=True, null=True)
    type_personnel = models.CharField(max_length=20, choices=TYPE_CHOICES)
    date_embauche = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.nom} {self.prenom} - {self.poste} ({self.type_personnel})"


# Create your models here.
