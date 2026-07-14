
from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from .models import Materiel, Category,  Arrivage, Vente
from .forms import MaterielForm
from .forms import CategoryForm
from django.core.paginator import Paginator
from .forms import ArrivageForm, VenteForm



def materiel_list(request):
    query = request.GET.get('q')

    materiels = Materiel.objects.select_related('categorie').all()

    if query:
        materiels = materiels.filter(nom__icontains=query)

    paginator = Paginator(materiels, 5)  # 5 par page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'inventory/materiel_list.html', {
        'page_obj': page_obj,
        'query': query
    })


def materiel_add(request):
    if request.method == "POST":
        form = MaterielForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('materiel_list')
    else:
        form = MaterielForm()

    return render(request, "inventory/materiel_add.html", {
        "form": form
    })



def materiel_edit(request, id):
    materiel = get_object_or_404(Materiel, id=id)

    if request.method == "POST":
        form = MaterielForm(request.POST, instance=materiel)
        if form.is_valid():
            form.save()
            return redirect('materiel_list')
    else:
        form = MaterielForm(instance=materiel)

    return render(request, "inventory/materiel_edit.html", {
        "form": form
    })


def materiel_delete(request, id):
    materiel = get_object_or_404(Materiel, id=id)

    if request.method == "POST":
        materiel.delete()
        return redirect('materiel_list')

    return render(request, "inventory/materiel_confirm_delete.html", {
        "materiel": materiel
    })

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'inventory/category_list.html', {
        'categories': categories
    })


def category_add(request):
    form = CategoryForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('category_list')

    return render(request, 'inventory/category_add.html', {
        'form': form
    })


def category_edit(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, instance=category)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('category_list')

    return render(request, 'inventory/category_add.html', {
        'form': form
    })


def category_delete(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    return redirect('category_list')

def arrivage_add(request):
    if request.method == "POST":
        form = ArrivageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("materiel_list")
    else:
        form = ArrivageForm()

    return render(request, "inventory/arrivage_add.html", {
        "form": form
    })


def vente_add(request):
    if request.method == "POST":
        form = VenteForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                materiel = Materiel.objects.select_for_update().get(
                    pk=form.cleaned_data["materiel"].pk
                )

                if form.cleaned_data["quantite"] > materiel.stock:
                    form.add_error(
                        None,
                        f"Stock insuffisant pour « {materiel.nom} ». "
                        f"Disponible : {materiel.stock} unité(s)."
                    )
                    return render(request, "inventory/vente_add.html", {"form": form})

                vente = form.save()

            return redirect("ticket_vente", pk=vente.id)
    else:
        form = VenteForm()

    return render(request, "inventory/vente_add.html", {
        "form": form
    })


def ticket_vente(request, pk):
    vente = get_object_or_404(Vente, pk=pk)

    return render(request, "inventory/ticket_vente.html", {
        "vente": vente
    })

   
 

def arrivage_list(request):
    arrivages = Arrivage.objects.select_related('materiel').order_by('-date')

    return render(
        request,
        'inventory/arrivage_list.html',
        {
            'arrivages': arrivages
        }
    )


def vente_list(request):
    ventes = Vente.objects.select_related('materiel').order_by('-date')

    return render(
        request,
        'inventory/vente_list.html',
        {
            'ventes': ventes
        }
    )
      