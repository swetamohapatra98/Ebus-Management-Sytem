from django import forms
from .models import *
from django.contrib.auth import get_user_model

User=get_user_model()

class DriverForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model=User
        fields = ['username','email','password']

class DriverRegdForm(forms.ModelForm):
    class Meta:
        model=DriverProfile
        exclude=['is_approved','user']

