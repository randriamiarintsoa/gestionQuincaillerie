# from django.db import models
# from .materiel import Materiel


# class Vente(models.Model):
#     materiel = models.ForeignKey(
#         Materiel,
#         on_delete=models.CASCADE,
#         related_name='ventes'
#     )
#     quantite = models.PositiveIntegerField()
#     date = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"-{self.quantite} {self.materiel.nom}"

#     @property
#     def montant(self):
#         return self.quantite * self.materiel.prix_unitaire



# from django.db import models
# from .materiel import Materiel

# class Vente(models.Model):
#     date = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Vente N°{self.id}"

   
# @property
# def montant_total(self):
#     return sum(
#         ligne.montant 
#         for ligne in self.lignes.all()
#     )

# class LigneVente(models.Model):
#     vente = models.ForeignKey(
#         Vente,
#         on_delete=models.CASCADE,
#         related_name="lignes"
#     )

#     materiel = models.ForeignKey(
#         Materiel,
#         on_delete=models.PROTECT,
#         related_name="lignes_vente"
#     )

#     quantite = models.PositiveIntegerField()

#     prix_unitaire = models.DecimalField(
#         max_digits=10,
#         decimal_places=2
#     )

#     def __str__(self):
#         return f"{self.materiel.nom} x {self.quantite}"

#     @property
#     def montant(self):
#         return self.quantite * self.prix_unitaire


from django.db import models
from .materiel import Materiel


class Vente(models.Model):
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Vente N°{self.id}"

    @property
    def montant_total(self):
        return sum(
            ligne.montant for ligne in self.lignes.all()
        )


class LigneVente(models.Model):

    vente = models.ForeignKey(
        Vente,
        on_delete=models.CASCADE,
        related_name="lignes"
    )

    materiel = models.ForeignKey(
        Materiel,
        on_delete=models.PROTECT,
        related_name="lignes_vente"
    )

    quantite = models.PositiveIntegerField()

    prix_unitaire = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )


    def __str__(self):
        return f"{self.materiel.nom} x {self.quantite}"


    @property
    def montant(self):
        return self.quantite * self.prix_unitaire