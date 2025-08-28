from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import register
from .views import home
from .views import custom_logout

urlpatterns = [
    # Activités
    path('activites/', views.liste_activites, name='liste_activites'),
    path('activites/ajouter/', views.ajouter_activite, name='ajouter_activite'),
    path('activites/<int:pk>/modifier/', views.modifier_activite, name='modifier_activite'),
    path('activites/<int:pk>/supprimer/', views.supprimer_activite, name='supprimer_activite'),

    # Temps passé
    path('temps/', views.liste_temps, name='liste_temps'),
    path('temps/ajouter/', views.ajouter_temps, name='ajouter_temps'),
    path('temps/<int:pk>/supprimer/', views.supprimer_temps, name='supprimer_temps'),

    # Statistiques
    path('statistiques/', views.statistiques, name='statistiques'),


     path('login/', auth_views.LoginView.as_view(template_name='tracker/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', register, name='register'),

    path('accueil/', home, name='home'),

    path('logout/', custom_logout, name='logout'),

    path('timer/', views.timer_view, name='timer'),
    path('enregistrer_temps/', views.enregistrer_temps, name='enregistrer_temps'),

]



