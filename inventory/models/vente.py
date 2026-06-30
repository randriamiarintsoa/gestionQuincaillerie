from django.db import models
from .materiel import Materiel

class Vente(models.Model):
    materiel = models.ForeignKey(
        Materiel,
        on_delete=models.CASCADE,
        related_name="ventes"
    )

    quantite = models.PositiveIntegerField()

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.materiel.nom} (-{self.quantite})"