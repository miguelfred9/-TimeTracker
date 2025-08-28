from django import forms
from .models import Activite, TempsPasse

class ActiviteForm(forms.ModelForm):
    class Meta:
        model = Activite
        fields = ['nom', 'categorie']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class TempsPasseForm(forms.ModelForm):
    class Meta:
        model = TempsPasse
        fields = ['activite', 'duree']  # Ne pas inclure 'user' ni 'date'

    def __init__(self, *args, **kwargs):
        # Extraire l'utilisateur si fourni
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        # Appliquer Bootstrap
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

        # Filtrer les activités selon l'utilisateur connecté
        if user:
            self.fields['activite'].queryset = Activite.objects.filter(utilisateur=user)
