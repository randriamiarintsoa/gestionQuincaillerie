from django.urls import path
from . import views

urlpatterns = [
    path('', views.materiel_list, name='materiel_list'),

    # Materiel
    path('materiel/add/', views.materiel_add, name='materiel_add'),
    path('materiel/edit/<int:id>/', views.materiel_edit, name='materiel_edit'),
    path('materiel/delete/<int:id>/', views.materiel_delete, name='materiel_delete'),

    # Categories
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_add, name='category_add'),
    path('categories/edit/<int:id>/', views.category_edit, name='category_edit'),
    path('categories/delete/<int:id>/', views.category_delete, name='category_delete'),

    path("arrivages/add/", views.arrivage_add, name="arrivage_add"),
    path("ventes/add/", views.vente_add, name="vente_add"),

    path("arrivages/", views.arrivage_list, name="arrivage_list"),
    path("ventes/", views.vente_list, name="vente_list"),

    path("vente/ticket/<int:pk>/", views.ticket_vente, name="ticket_vente"),
]