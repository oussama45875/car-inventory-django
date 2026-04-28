from django import forms
from .models import Car

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ['brand', 'model', 'year', 'price', 'fuel', 'mileage']
        widgets = {
            'brand':   forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Toyota'}),
            'model':   forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Corolla'}),
            'year':    forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 2022'}),
            'price':   forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 25000'}),
            'fuel':    forms.Select(attrs={'class': 'form-select'}),
            'mileage': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 45000'}),
        }
        labels = {
            'brand':   'Marque',
            'model':   'Modèle',
            'year':    'Année',
            'price':   'Prix (TND)',
            'fuel':    'Carburant',
            'mileage': 'Kilométrage',
        }
