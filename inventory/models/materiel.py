from django.db import models
from .category import Category


# class Materiel(models.Model):
#     nom = models.CharField(max_length=200)
#     categorie = models.ForeignKey(
#         Category,
#         on_delete=models.PROTECT,
#         related_name='materiels'
#     )

#     prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)

#     fournisseur = models.CharField(max_length=200, blank=True, null=True)
#     description = models.TextField(blank=True, null=True)

#     date_creation = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.nom

#     # ✅ STOCK DOIT ÊTRE ICI (dans Materiel)
#     @property
#     def stock(self):
#         total_entree = sum(a.quantite for a in self.arrivages.all())
#         total_sortie = sum(v.quantite for v in self.ventes.all())
#         return total_entree - total_sortie


# class Materiel(models.Model):
#     nom = models.CharField(max_length=200)
#     categorie = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='materiels')
#     prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)

#     fournisseur = models.CharField(max_length=200, blank=True, null=True)
#     description = models.TextField(blank=True, null=True)
#     date_creation = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.nom

#     @property
#     def stock(self):
#         total_entree = sum(a.quantite for a in self.arrivages.all())
#         total_sortie = sum(v.quantite for v in self.ventes.all())
#         return total_entree - total_sortie


class Materiel(models.Model):
    nom = models.CharField(max_length=200)

    categorie = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='materiels'
    )

    prix_unitaire = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    stock = models.PositiveIntegerField(default=0)

    fournisseur = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    date_creation = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.nom