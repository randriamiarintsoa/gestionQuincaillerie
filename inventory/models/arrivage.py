from django.db import models
from .materiel import Materiel

class Arrivage(models.Model):
    materiel = models.ForeignKey(
        Materiel,
        on_delete=models.CASCADE,
        related_name="arrivages"
    )

    quantite = models.PositiveIntegerField()

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.materiel.nom} (+{self.quantite})"