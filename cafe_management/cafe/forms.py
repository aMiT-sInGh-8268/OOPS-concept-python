from django import forms
from .models import MenuItem


class MenuItemForm(forms.ModelForm):

    class Meta:
        model = MenuItem

        fields = [
            'name',
            'category',
            'price',
            'description',
            'available'
        ]

        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'form-control'}
            ),

            'category': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'price': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'min': '0',
                    'step': '0.01'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3
                }
            ),

            'available': forms.CheckboxInput(
                attrs={'class': 'form-check-input'}
            ),
        }