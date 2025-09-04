from django import forms
from .models import Registro

class RegistroForm(forms.ModelForm):
    class Meta:
        model = Registro
        fields = ['mci', 'descricao']
        widgets = {
            'mci': forms.TextInput(attrs={
                'maxlength': 9,
                'pattern': '[0-9]+',
                'title': 'Somente números',
                'placeholder': 'Digite o MCI'
            }),
            'descricao': forms.Textarea(attrs={
                'maxlength': 100,
                'rows': 3,
                'placeholder': 'Descreva o atendimento'
            }),
        }