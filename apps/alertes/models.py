from django.db import models
from apps.employes.models import Employe

class Alerte(models.Model):
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)

    date = models.DateField()

    type_alerte = models.CharField(max_length=50)
    message = models.TextField()

    niveau = models.CharField(
        max_length=10,
        choices=[
            ('info', 'Info'),
            ('warning', 'Warning'),
            ('critique', 'Critique')
        ]
    )

    traitee = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'alertes'
