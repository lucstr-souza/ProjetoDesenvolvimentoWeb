from datetime import date
from django.test import TestCase,Client
from django.urls import reverse
from accounts.models import User
from .models import Book,LibraryItem,ReadingSession,AnnualGoal

class EstanteTests(TestCase):
 
 def setUp(self):
  self.user=User.objects.create_user(email='teste@example.com',password='SenhaForte123!',nome='Leitora')
  self.client=Client(); self.client.login(email='teste@example.com',password='SenhaForte123!')
  self.book=Book.objects.create(titulo='Livro teste',autor='Autora',num_paginas=100)
  self.item=LibraryItem.objects.create(usuario=self.user,livro=self.book)
  
 def test_dashboard_requires_login(self):
  self.client.logout(); response=self.client.get(reverse('dashboard')); self.assertEqual(response.status_code,302)

 def test_user_sees_only_own_library(self):
  other=User.objects.create_user(email='outro@example.com',password='SenhaForte123!',nome='Outro')
  book=Book.objects.create(titulo='Privado',autor='Outro')
  LibraryItem.objects.create(usuario=other,livro=book)
  response=self.client.get(reverse('library_list'))
  self.assertContains(response,'Livro teste'); self.assertNotContains(response,'Privado')

 def test_reading_session_updates_progress(self):
  ReadingSession.objects.create(item_biblioteca=self.item,data_sessao=date.today(),paginas_lidas=20,tempo_minutos=30)
  self.item.refresh_from_db(); self.assertEqual(self.item.paginas_lidas,20); self.assertEqual(self.item.progresso,20)

 def test_api_is_authenticated(self):
  self.client.logout(); response=self.client.get('/api/v1/leituras/'); self.assertIn(response.status_code,[302,401,403])
 
 def test_report_csv(self):
  response=self.client.get(reverse('export_csv')); self.assertEqual(response.status_code,200); self.assertIn('text/csv',response['Content-Type'])
