from django.shortcuts import render, redirect, get_object_or_404
from .models import Activite, TempsPasse
from .forms import ActiviteForm, TempsPasseForm
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
import datetime
from django.utils.timezone import now
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.db.models import Sum
from django.utils.timezone import now, timedelta
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import TempsPasse
from django.contrib.auth import logout

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import TempsPasse, Activite




# ACTIVITÉS CRUD

@login_required
def liste_activites(request):
    activites = Activite.objects.filter(utilisateur=request.user)
    return render(request, 'tracker/liste_activites.html', {'activites': activites})

@login_required
def ajouter_activite(request):
    if request.method == 'POST':
        form = ActiviteForm(request.POST)
        if form.is_valid():
            activite = form.save(commit=False)
            activite.utilisateur = request.user
            activite.save()
            return redirect('liste_activites')
    else:
        form = ActiviteForm()
    return render(request, 'tracker/formulaire.html', {'form': form, 'titre': "Ajouter une activité"})

@login_required
def modifier_activite(request, pk):
    activite = get_object_or_404(Activite, pk=pk, utilisateur=request.user)
    form = ActiviteForm(request.POST or None, instance=activite)
    if form.is_valid():
        form.save()
        return redirect('liste_activites')
    return render(request, 'tracker/formulaire.html', {'form': form, 'titre': "Modifier l'activité"})

@login_required
def supprimer_activite(request, pk):
    activite = get_object_or_404(Activite, pk=pk, utilisateur=request.user)
    if request.method == 'POST':
        activite.delete()
        return redirect('liste_activites')
    return render(request, 'tracker/confirmer_suppression.html', {'objet': activite, 'type_objet': 'activité'})

# TEMPS PASSE CRUD

@login_required
def liste_temps(request):
    temps = TempsPasse.objects.filter(activite__utilisateur=request.user).select_related('activite')
    return render(request, 'tracker/liste_temps.html', {'temps': temps})

@login_required
def ajouter_temps(request):
    if request.method == 'POST':
        form = TempsPasseForm(request.POST)
        if form.is_valid():
            temps = form.save()
            return redirect('liste_temps')
    else:
        form = TempsPasseForm()
        form.fields['activite'].queryset = Activite.objects.filter(utilisateur=request.user)
    return render(request, 'tracker/formulaire.html', {'form': form, 'titre': "Ajouter du temps passé"})

@login_required
def supprimer_temps(request, pk):
    temps = get_object_or_404(TempsPasse, pk=pk, activite__utilisateur=request.user)
    if request.method == 'POST':
        temps.delete()
        return redirect('liste_temps')
    return render(request, 'tracker/confirmer_suppression.html', {'objet': temps, 'type_objet': 'enregistrement de temps'})


@login_required
def statistiques(request):
    today = now().date()
    start_date = today - timedelta(days=6)

    # 1. Temps par jour (7 derniers jours)
    temps_jour = (
        TempsPasse.objects
        .filter(activite__utilisateur=request.user, date__range=[start_date, today])
        .values('date')
        .annotate(total=Sum('duree'))
        .order_by('date')
    )

    labels_jour = []
    data_jour = []
    for i in range(7):
        jour = start_date + timedelta(days=i)
        jour_str = jour.strftime('%A')  # e.g. Lundi
        labels_jour.append(jour_str)
        jour_data = next((entry['total'] for entry in temps_jour if entry['date'] == jour), 0)
        data_jour.append(jour_data)

    # 2. Temps par catégorie
    temps_cat = (
        TempsPasse.objects
        .filter(activite__utilisateur=request.user, date__gte=start_date)
        .values('activite__categorie')
        .annotate(total=Sum('duree'))
    )

    labels_cat = [entry['activite__categorie'] for entry in temps_cat]
    data_cat = [entry['total'] for entry in temps_cat]

    return render(request, 'tracker/statistiques.html', {
        'labels_jour': labels_jour,
        'data_jour': data_jour,
        'labels_cat': labels_cat,
        'data_cat': data_cat,
    })


def home(request):
    return render(request, 'tracker/home.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # Redirige vers la page login
    else:
        form = UserCreationForm()
    return render(request, 'tracker/formulaire.html', {'form': form})


def custom_logout(request):
    logout(request)
    return redirect('login')  # ou 'login'


@csrf_exempt  # ⚠️ À retirer après les tests
@login_required
def enregistrer_temps(request):
    if request.method != "POST":
        return JsonResponse({"error": "Méthode non autorisée"}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "JSON invalide"}, status=400)

    activite_id = data.get("activite_id")
    duree = data.get("duree")

    if not activite_id or duree is None:
        return JsonResponse({"error": "Données manquantes"}, status=400)

    try:
        activite = Activite.objects.get(id=activite_id, utilisateur=request.user)
    except Activite.DoesNotExist:
        return JsonResponse({"error": "Activité inconnue"}, status=404)

    # ✅ Ajoute la date du jour
    TempsPasse.objects.create(
        user=request.user,
        activite=activite,
        duree=duree,
        date=now().date()
    )

    return JsonResponse({"success": True})


@login_required
def timer_view(request):
    activites = Activite.objects.filter(utilisateur=request.user)
    return render(request, 'tracker/timer.html', {'activites': activites})

@login_required
def ajouter_temps(request):
    if request.method == 'POST':
        form = TempsPasseForm(request.POST)
        if form.is_valid():
            temps = form.save(commit=False)  
            temps.user = request.user        
            temps.save()                     
            return redirect('liste_temps')  
    else:
        form = TempsPasseForm()
        form.fields['activite'].queryset = Activite.objects.filter(utilisateur=request.user)  
    
    return render(request, 'tracker/ajouter_temps.html', {'form': form})
