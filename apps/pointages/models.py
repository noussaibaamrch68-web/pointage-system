from django.db import models
from apps.employes.models import Employe

class Pointage(models.Model):
    employe = models.ForeignKey(
        Employe,
        on_delete=models.CASCADE
    )

    date_pointage = models.DateField()

    heure_entree = models.TimeField(null=True, blank=True)
    heure_sortie = models.TimeField(null=True, blank=True)

    heures_reelles = models.CharField(
        max_length=10,
        null=True,
        blank=True
    )

    service_csv = models.CharField(max_length=150)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('employe', 'date_pointage', 'heure_entree', 'heure_sortie')
