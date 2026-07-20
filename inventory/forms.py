from django import forms
from .models import Materiel, Category, Arrivage, Vente, LigneVente
from django.forms import modelformset_factory
from django.forms import inlineformset_factory




class MaterielForm(forms.ModelForm):
    class Meta:
        model = Materiel
        fields = [
            'nom',
            'categorie',
            'prix_unitaire',
            'fournisseur',
            'description',
        ]


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['nom']


class ArrivageForm(forms.ModelForm):
    class Meta:
        model = Arrivage
        fields = [
            "materiel",
            "quantite",
        ]


# class VenteForm(forms.ModelForm):
#     class Meta:
#         model = Vente
#         fields = [
#             "materiel",
#             "quantite",
#         ]

#     def clean(self):
#         cleaned_data = super().clean()
#         materiel = cleaned_data.get("materiel")
#         quantite = cleaned_data.get("quantite")

#         if materiel and quantite:
#             if quantite > materiel.stock:
#                 raise forms.ValidationError(
#                     f"Stock insuffisant pour « {materiel.nom} ». "
#                     f"Stock disponible : {materiel.stock} unité(s)."
#                 )
#         return cleaned_data


# class LigneVenteForm(forms.ModelForm):

#     class Meta:
#         model = LigneVente
#         fields = [
#             "materiel",
#             "quantite"
#         ]


# LigneVenteFormSet = inlineformset_factory(
#     Vente,
#     LigneVente,
#     form=LigneVenteForm,
#     extra=3,
#     can_delete=True
# )

class LigneVenteForm(forms.ModelForm):

    class Meta:
        model = LigneVente
        fields = [
            "materiel",
            "quantite"
        ]


LigneVenteFormSet = inlineformset_factory(
    Vente,
    LigneVente,
    form=LigneVenteForm,
    extra=3,
    can_delete=True
)