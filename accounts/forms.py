from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']



class ProfileUpdateForm(forms.ModelForm):

    class Meta:
        model = Profile

        fields = [
            'profile_picture',
            'phone_number',
            'address',
            'bio',
        ]

        widgets = {
            'profile_picture': forms.FileInput(
                attrs={
                    'accept': 'image/*',
                    'class': 'profile-file-input',
                }
            ),
        }


class UsernameUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username']
        labels = {
            'username': 'Username',
        }
        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Enter your preferred username',
                'class': 'form-control',
            }),
        }