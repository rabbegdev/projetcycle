from django.db import models

class Etudiant(models.Model):
    nom = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.nom

class Datavelo(models.Model):
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre
# Create your models here.
