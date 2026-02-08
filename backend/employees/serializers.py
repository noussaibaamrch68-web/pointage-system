from rest_framework import serializers
from .models import Employes, Services

class EmployeSerializer(serializers.ModelSerializer):
    service_nom = serializers.CharField(source="service.nom_service", read_only=True)

    class Meta:
        model = Employes
        fields = [
            "id",
            "matricule",
            "nom_fr",
            "prenom_fr",
            "poste",
            "statut",
            "service_nom",
            "date_embauche",
        ]
