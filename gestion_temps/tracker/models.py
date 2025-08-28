from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Activite(models.Model):
    CATEGORIES = [
        ('etude', 'Étude'),
        ('maison', 'Maison'),
        ('loisir', 'Loisir'),
        ('telephone', 'Téléphone'),
        ('sommeil', 'Sommeil'),
        ('autre', 'Autre'),
    ]
    
    nom = models.CharField(max_length=100)
    categorie = models.CharField(max_length=20, choices=CATEGORIES)
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nom} ({self.get_categorie_display()})"

class TempsPasse(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    activite = models.ForeignKey(Activite, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    duree = models.IntegerField(help_text="Durée en minutes", default=30)

    def __str__(self):
        return f"{self.activite.nom} - {self.duree} min le {self.date}"
