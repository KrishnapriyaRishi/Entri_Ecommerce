from django import forms
from django.forms import ValidationError
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class RegForm(UserCreationForm):
	class Meta:
		model = User
		# fields = '__all__'
		fields = ['username','email']

class ProfileEditForm(forms.ModelForm):
	class Meta:
		model=Profile
		exclude =['user']
		# fields='__all__'