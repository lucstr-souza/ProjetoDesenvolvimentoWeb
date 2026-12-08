from rest_framework import viewsets,filters
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from library.models import Book,LibraryItem,ReadingSession,AnnualGoal
from .serializers import BookSerializer,LibraryItemSerializer,ReadingSessionSerializer,AnnualGoalSerializer

class OwnedQuerysetMixin:
 permission_classes=[IsAuthenticated]


class BookViewSet(OwnedQuerysetMixin,viewsets.ModelViewSet):
 serializer_class=BookSerializer; queryset=Book.objects.all(); filter_backends=[filters.SearchFilter]; search_fields=['titulo','autor','genero']
 def get_queryset(self): return Book.objects.filter(itens_biblioteca__usuario=self.request.user).distinct()
 def perform_create(self,serializer):
  book=serializer.save(); LibraryItem.objects.create(usuario=self.request.user,livro=book)

class LibraryItemViewSet(OwnedQuerysetMixin,viewsets.ModelViewSet):
 serializer_class=LibraryItemSerializer; filter_backends=[DjangoFilterBackend,filters.SearchFilter]; filterset_fields=['status_leitura','nota']; search_fields=['livro__titulo','livro__autor']
 def get_queryset(self): return LibraryItem.objects.filter(usuario=self.request.user).select_related('livro')
 def perform_create(self,serializer): serializer.save(usuario=self.request.user)

class ReadingSessionViewSet(OwnedQuerysetMixin,viewsets.ModelViewSet):
 serializer_class=ReadingSessionSerializer; queryset=ReadingSession.objects.all()
 def get_queryset(self): return ReadingSession.objects.filter(item_biblioteca__usuario=self.request.user).select_related('item_biblioteca')

class AnnualGoalViewSet(OwnedQuerysetMixin,viewsets.ModelViewSet):
 serializer_class=AnnualGoalSerializer; queryset=AnnualGoal.objects.all()
 def get_queryset(self): return AnnualGoal.objects.filter(usuario=self.request.user)
 def perform_create(self,serializer): serializer.save(usuario=self.request.user)
