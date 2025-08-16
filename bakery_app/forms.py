from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder': 'Enter Your Password',
        'style': 'width:100%;padding:10px;border:1px solid #f0c2b8;border-radius:6px;margin-top:5px;'
    }))
    terms = forms.BooleanField(required=True)

    class Meta:
        model = User
        fields = ['email', 'password', 'first_name', 'last_name']
        widgets = {
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter Your E-Mail',
                'style': 'width:100%;padding:10px;border:1px solid #f0c2b8;border-radius:6px;margin-top:5px;'
            }),
            'first_name': forms.TextInput(attrs={
                'placeholder': 'First Name',
                'style': 'width:100%;padding:10px;border:1px solid #f0c2b8;border-radius:6px;margin-top:5px;'
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'Last Name',
                'style': 'width:100%;padding:10px;border:1px solid #f0c2b8;border-radius:6px;margin-top:5px;'
            }),
        }
