from django.urls import path
from .views import *

urlpatterns = [
    path('', accueil, name='accueil'),

    path('connexion/', connexion_utilisateur, name='connexion'),
    path('deconnexion/', deconnexion_utilisateur, name='deconnexion'),

    path('cours/', liste_cours, name='liste_cours'),
    path('cours/ajouter/', ajouter_cours, name='ajouter_cours'),
    path('cours/modifier/<int:id>/', modifier_cours, name='modifier_cours'),
    path('cours/supprimer/<int:id>/', supprimer_cours, name='supprimer_cours'),

    path('enseignants/', liste_enseignants, name='liste_enseignants'),
    path('enseignant/ajouter/', ajouter_enseignant, name='ajouter_enseignant'),
    path('enseignant/modifier/<int:id>/', modifier_enseignant, name='modifier_enseignant'),
    path('enseignant/supprimer/<int:id>/', supprimer_enseignant, name='supprimer_enseignant'),
]