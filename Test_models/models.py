from django.db import models

class Kitob(models.Model):
    nom = models.CharField(max_length=100)
    muallif = models.CharField(max_length=100)

    def __str__(self):
        return self.nom


class Talaba(models.Model):
    ism = models.CharField(max_length=100)
    yosh = models.IntegerField()

    def __str__(self):
        return self.ism


class Kurs(models.Model):
    nom = models.CharField(max_length=100)
    davomiylik = models.IntegerField()

    def __str__(self):
        return self.nom