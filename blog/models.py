from django.db import models

# Create your models here.
class Notatka(models.Model):
    tytul = models.CharField(max_length=200)
    tresc = models.TextField()