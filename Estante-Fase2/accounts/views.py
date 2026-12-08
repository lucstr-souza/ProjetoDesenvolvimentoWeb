from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import SignUpForm

def signup(request):
 if request.user.is_authenticated: return redirect('dashboard')
 form=SignUpForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  user=form.save(); login(request,user); messages.success(request,'Conta criada com sucesso. Boas-vindas ao Estante!'); return redirect('dashboard')
 return render(request,'accounts/signup.html',{'form':form})
