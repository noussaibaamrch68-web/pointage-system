from django.db import models

class Service(models.Model):
    nom = models.CharField(max_length=150)

    def __str__(self):
        return self.nom

class Employe(models.Model):
    matricule = models.CharField(max_length=50, unique=True)

    nom_fr = models.CharField(max_length=100)
    prenom_fr = models.CharField(max_length=100)

    nom_ar = models.CharField(max_length=100)
    prenom_ar = models.CharField(max_length=100)

    date_naissance = models.DateField()
    adresse = models.TextField()

    telephone = models.CharField(max_length=20)

    num_securite_sociale = models.CharField(max_length=50)
    num_compte = models.CharField(max_length=50)

    poste = models.CharField(max_length=100)

    date_embauche = models.DateField()

    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True
    )

    situation_familiale = models.CharField(
        max_length=50,
        choices=[
            ('celibataire', 'Célibataire'),
            ('marie', 'Marié'),
            ('divorce', 'Divorcé'),
        ]
    )

    nombre_enfants = models.PositiveIntegerField(default=0)

    resident = models.BooleanField(default=True)

    statut = models.CharField(
        max_length=10,
        choices=[
            ('actif', 'Actif'),
            ('inactif', 'Inactif')
        ],
        default='actif'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.matricule} - {self.nom_fr} {self.prenom_fr}"

class Enfant(models.Model):
    employe = models.ForeignKey(
        Employe,
        on_delete=models.CASCADE,
        related_name='enfants'
    )
    date_naissance = models.DateField()
