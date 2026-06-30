from django import forms
from .models import Materiel, Category, Arrivage, Vente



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

class VenteForm(forms.ModelForm):
    class Meta:
        model = Vente
        fields = [
            "materiel",
            "quantite",
        ]