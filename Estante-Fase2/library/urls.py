from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns=[path('',views.dashboard,name='dashboard'),path('biblioteca/',views.library_list,name='library_list'),path('livros/adicionar/',views.book_create,name='book_create'),path('livros/<int:pk>/',views.book_detail,name='book_detail'),path('livros/<int:pk>/editar/',views.book_update,name='book_update'),path('livros/<int:pk>/excluir/',views.book_delete,name='book_delete'),path('pesquisar-open-library/',views.openlibrary_search,name='openlibrary_search'),path('meta-anual/',views.goal_manage,name='goal_manage')]
