from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.db.models import Sum

class Book(models.Model):
 titulo=models.CharField(max_length=255)
 autor=models.CharField(max_length=255)
 genero=models.CharField(max_length=108,blank=True)
 num_paginas=models.PositiveIntegerField(null=True,blank=True,validators=[MinValueValidator(1)])
 ano_publicacao=models.PositiveIntegerField(null=True,blank=True,validators=[MinValueValidator(1),MaxValueValidator(3000)])
 capa_url=models.URLField(max_length=500,blank=True)
 open_library_id=models.CharField(max_length=100,blank=True,db_index=True)
 criado_em=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=['titulo']
 def __str__(self): return f'{self.titulo} — {self.autor}'

class LibraryItem(models.Model):
 class Status(models.TextChoices):
  WANT='quero_ler','Quero ler'; READING='lendo','Lendo'; READ='lido','Lido'; DROPPED='abandonado','Abandonado'
 usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='itens_biblioteca')
 livro=models.ForeignKey(Book,on_delete=models.CASCADE,related_name='itens_biblioteca')
 status_leitura=models.CharField(max_length=20,choices=Status.choices,default=Status.WANT)
 nota=models.PositiveSmallIntegerField(null=True,blank=True,validators=[MinValueValidator(1),MaxValueValidator(5)])
 paginas_lidas=models.PositiveIntegerField(default=0)
 data_adicao=models.DateTimeField(auto_now_add=True)
 data_inicio=models.DateField(null=True,blank=True)
 data_conclusao=models.DateField(null=True,blank=True)

 class Meta:
  ordering=['-data_adicao']; constraints=[models.UniqueConstraint(fields=['usuario','livro'],name='uk_usuario_livro')]
 def __str__(self): return f'{self.livro.titulo} ({self.usuario})'
 @property
 def progresso(self):
  total=self.livro.num_paginas or 0
  if not total: return 0
  return min(100,round(self.paginas_lidas/total*100))
 
class ReadingSession(models.Model):
 item_biblioteca=models.ForeignKey(LibraryItem,on_delete=models.CASCADE,related_name='sessoes')
 data_sessao=models.DateField()
 paginas_lidas=models.PositiveIntegerField(validators=[MinValueValidator(1)])
 tempo_minutos=models.PositiveIntegerField(null=True,blank=True)
 data_registro=models.DateTimeField(auto_now_add=True)

 class Meta: ordering=['-data_sessao','-data_registro']
 def save(self,*args,**kwargs):
  super().save(*args,**kwargs)
  total=self.item_biblioteca.sessoes.aggregate(total=Sum('paginas_lidas'))['total'] or 0
  self.item_biblioteca.paginas_lidas=total
  self.item_biblioteca.save(update_fields=['paginas_lidas'])
 def __str__(self): return f'{self.item_biblioteca.livro.titulo} - {self.data_sessao}'
 
class AnnualGoal(models.Model):
 usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='metas_anuais')
 ano=models.PositiveIntegerField(validators=[MinValueValidator(2000),MaxValueValidator(3000)])
 qtd_livros_objetivo=models.PositiveIntegerField(validators=[MinValueValidator(1)])
 criado_em=models.DateTimeField(auto_now_add=True)
 class Meta:
  ordering=['-ano']; constraints=[models.UniqueConstraint(fields=['usuario','ano'],name='uk_usuario_ano')]
 def __str__(self): return f'Meta {self.ano}: {self.qtd_livros_objetivo} livros'
 @property
 def concluidos(self): return self.usuario.itens_biblioteca.filter(status_leitura='lido',data_conclusao__year=self.ano).count()
 @property
 def progresso(self): return min(100,round(self.concluidos/self.qtd_livros_objetivo*100))
