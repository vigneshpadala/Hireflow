from django import forms
from django.contrib.auth.models import User
from .models import UserProfile, Candidate


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=UserProfile.ROLE_CHOICES)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']



class CandidateForm(forms.ModelForm):
    name = forms.CharField()
    email = forms.EmailField()

    class Meta:
        model = Candidate
        fields = ['name', 'email', 'skills', 'experience', 'projects']