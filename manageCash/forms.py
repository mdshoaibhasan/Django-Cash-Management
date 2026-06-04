from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class RegisterForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ['username', 'email', 'password1', 'password2']


class LoginForm(AuthenticationForm):
    class Meta:
        model = UserModel
        fields = ['username','password1']

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = ProfileModel
        fields = '__all__'
        exclude =['user']


class AddCashForm(forms.ModelForm):
    class Meta:
        model = AddCashModel
        fields = '__all__'
        exclude =['user']

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = ExpenseModel
        fields = '__all__'
        exclude =['user']


