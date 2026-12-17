from django import forms
from .models import Member


class MemberForm(forms.ModelForm):

    class Meta:

        model = Member

        fields = [
            'name',
            'age',
            'city',
            'membership_type'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter name'
            }),

            'age': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter age',
                'min': 1
            }),

            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter city'
            }),

            'membership_type': forms.Select(attrs={
                'class': 'form-select'
            }),
        }