from django.db import models

class Excursion(models.Model):
    nom = models.CharField(max_length=200)
    description = models.TextField()
    prix = models.IntegerField()
    image = models.ImageField(upload_to='excursions/', null=True, blank=True)

    def __str__(self):
        return self.nom


class Reservation(models.Model):
    excursion = models.ForeignKey(Excursion, on_delete=models.CASCADE)
    nom_client = models.CharField(max_length=200)
    email = models.EmailField()
    telephone = models.CharField(max_length=20)
    date_reservation = models.DateField()
    nombre_personnes = models.IntegerField()
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom_client} - {self.excursion.nom}"
# Create your models here.
