# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Absences(models.Model):
    id = models.AutoField(primary_key=True)
    employe = models.ForeignKey('Employes', models.DO_NOTHING)
    date_debut = models.DateField()
    date_fin = models.DateField()
    motif = models.TextField(blank=True, null=True)
    justifie = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'absences'


class Alertes(models.Model):
    id = models.AutoField(primary_key=True)
    employe = models.ForeignKey('Employes', models.DO_NOTHING, blank=True, null=True)
    date = models.DateField()
    type_alerte = models.CharField(max_length=100, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    niveau = models.TextField(blank=True, null=True)  # This field type is a guess.
    traitee = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'alertes'


class Employes(models.Model):
    id = models.AutoField(primary_key=True)
    matricule = models.CharField(unique=True, max_length=20)
    nom_fr = models.CharField(max_length=100)
    prenom_fr = models.CharField(max_length=100)
    nom_ar = models.CharField(max_length=100, blank=True, null=True)
    prenom_ar = models.CharField(max_length=100, blank=True, null=True)
    date_naissance = models.DateField(null=True, blank=True)
    annee_naissance = models.IntegerField(null=True, blank=True)
    adresse = models.TextField(blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    num_securite_sociale = models.CharField(max_length=30, blank=True, null=True)
    num_compte_bancaire = models.CharField(max_length=50, blank=True, null=True)
    poste = models.CharField(max_length=100, blank=True, null=True)
    service = models.ForeignKey('Services', models.DO_NOTHING, blank=True, null=True)
    date_embauche = models.DateField(blank=True, null=True)
    salaire_base = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    primes = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    situation_familiale = models.TextField(blank=True, null=True)  # This field type is a guess.
    nombre_enfants = models.IntegerField(blank=True, null=True)
    reside = models.BooleanField(blank=True, null=True)
    statut = models.TextField(blank=True, null=True)  # This field type is a guess.
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employes'


class Enfants(models.Model):
    id = models.AutoField(primary_key=True)
    employe = models.ForeignKey(Employes, models.DO_NOTHING)
    nom_enfant = models.CharField(max_length=100, blank=True, null=True)
    date_naissance = models.DateField()
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'enfants'


class ParametresSysteme(models.Model):
    heures_travail_jour = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'parametres_systeme'


class Pointages(models.Model):
    employe = models.ForeignKey(Employes, models.DO_NOTHING)
    date_pointage = models.DateField()
    heure_pointage = models.TimeField()
    type = models.TextField()  # This field type is a guess.
    source_fichier = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'pointages'


class PresencesJournalieres(models.Model):
    employe = models.ForeignKey(Employes, models.DO_NOTHING)
    date = models.DateField()
    heure_entree = models.TimeField(blank=True, null=True)
    heure_sortie = models.TimeField(blank=True, null=True)
    heures_travaillees = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    statut = models.TextField()  # This field type is a guess.
    created_at = models.DateTimeField(blank=True, null=True)
    heures_calculees_machine = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'presences_journalieres'
        unique_together = (('employe', 'date'),)


class Production(models.Model):
    date = models.DateField(unique=True)
    valeur_production = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'production'


class Services(models.Model):
    id = models.AutoField(primary_key=True)
    nom_service = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'services'
