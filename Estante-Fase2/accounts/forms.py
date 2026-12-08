from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class SignUpForm(UserCreationForm):
 class Meta:
  model=User; fields=('nome','email')
 def clean_email(self):
  email=self.cleaned_data['email'].lower().strip()
  if User.objects.filter(email__iexact=email).exists(): raise forms.ValidationError('Este e-mail já está cadastrado.')
  return email
