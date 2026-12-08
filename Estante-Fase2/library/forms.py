from django import forms
from .models import Book, LibraryItem, ReadingSession, AnnualGoal

class BookForm(forms.ModelForm):
 class Meta:
  model=Book; fields=('titulo','autor','genero','ano_publicacao','num_paginas','capa_url','open_library_id')

class LibraryItemForm(forms.ModelForm):
 class Meta:
  model=LibraryItem; fields=('status_leitura','nota','data_inicio','data_conclusao')

class ReadingSessionForm(forms.ModelForm):
 class Meta:
  model=ReadingSession; fields=('data_sessao','paginas_lidas','tempo_minutos'); widgets={'data_sessao':forms.DateInput(attrs={'type':'date'})}
 def clean_paginas_lidas(self):
  value=self.cleaned_data['paginas_lidas']
  if value<1: raise forms.ValidationError('Informe ao menos uma página.')
  return value
 
class AnnualGoalForm(forms.ModelForm):
 class Meta:
  model=AnnualGoal; fields=('ano','qtd_livros_objetivo')
