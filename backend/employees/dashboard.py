from datetime import date
from django.db.models import Sum
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import (
    Employes,
    PresencesJournalieres,
    Absences,
    Alertes,
    Production
)
def total_employes():
    return Employes.objects.count()
def presents_aujourdhui():
    today = date.today()
    return PresencesJournalieres.objects.filter(
        date=today,
        statut="present"
    ).count()
def absents_aujourdhui():
    today = date.today()
    return Absences.objects.filter(
        date_debut__lte=today,
        date_fin__gte=today
    ).count()
from django.db.models import Count

def oublis_pointage():
    today = date.today()
    return (
        PresencesJournalieres.objects
        .filter(date=today, statut="incomplet")
        .count()
    )
def alertes_actives():
    return Alertes.objects.filter(traitee=False).count()
def masse_salariale():
    result = Employes.objects.aggregate(
        total=Sum("salaire_base") + Sum("primes")
    )
    return result["total"] or 0
def rentabilite():
    today = date.today()
    prod = Production.objects.filter(date=today).aggregate(
        total=Sum("valeur_production")
    )["total"] or 0

    salaires = masse_salariale()

    ratio = round((prod / salaires) * 100, 2) if salaires > 0 else 0

    return {
        "production": prod,
        "salaires": salaires,
        "ratio": ratio
    }
@api_view(["GET"])
def dashboard_stats(request):
    data = {
        "total_employes": total_employes(),
        "presents": presents_aujourdhui(),
        "absents": absents_aujourdhui(),
        "oublis_pointage": oublis_pointage(),
        "alertes": alertes_actives(),
        "masse_salariale": masse_salariale(),
        "rentabilite": rentabilite(),
    }
    return Response(data)
