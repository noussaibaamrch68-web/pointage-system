from django.db import models
from apps.employes.models import Employe

class PresenceJournaliere(models.Model):
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)

    date = models.DateField()

    heure_entree = models.TimeField(null=True)
    heure_sortie = models.TimeField(null=True)

    heures_travaillees = models.DecimalField(
        max_digits=4,
        decimal_places=2
    )

    statut = models.CharField(
        max_length=15,
        choices=[
            ('present', 'Présent'),
            ('absent', 'Absent'),
            ('incomplet', 'Incomplet')
        ]
    )

    class Meta:
        managed = False   # 🔥 très important
        db_table = 'presences_journalieres'
