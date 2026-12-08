from rest_framework import serializers
from library.models import Book,LibraryItem,ReadingSession,AnnualGoal

class BookSerializer(serializers.ModelSerializer):
 class Meta: model=Book; fields=('id','titulo','autor','genero','num_paginas','ano_publicacao','capa_url','open_library_id')
class LibraryItemSerializer(serializers.ModelSerializer):
 
 livro=BookSerializer(read_only=True); livro_id=serializers.PrimaryKeyRelatedField(queryset=Book.objects.all(),source='livro',write_only=True)
 class Meta: model=LibraryItem; fields=('id','livro','livro_id','status_leitura','nota','paginas_lidas','data_adicao','data_inicio','data_conclusao','progresso'); read_only_fields=('id','data_adicao','paginas_lidas','progresso')
 def validate_livro(self,value):
  request=self.context.get('request')
  if request and LibraryItem.objects.filter(usuario=request.user,livro=value).exists(): raise serializers.ValidationError('Este livro já está na sua biblioteca.')
  return value

class ReadingSessionSerializer(serializers.ModelSerializer):
 class Meta: model=ReadingSession; fields=('id','item_biblioteca','data_sessao','paginas_lidas','tempo_minutos','data_registro'); read_only_fields=('id','data_registro')
 def validate_item_biblioteca(self,value):
  if value.usuario_id!=self.context['request'].user.id: raise serializers.ValidationError('Item não pertence ao usuário autenticado.')
  return value

class AnnualGoalSerializer(serializers.ModelSerializer):
 class Meta: model=AnnualGoal; fields=('id','ano','qtd_livros_objetivo','criado_em'); read_only_fields=('id','criado_em')
