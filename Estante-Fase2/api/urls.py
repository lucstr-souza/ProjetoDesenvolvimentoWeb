from rest_framework.routers import DefaultRouter
from .views import BookViewSet,LibraryItemViewSet,ReadingSessionViewSet,AnnualGoalViewSet


router=DefaultRouter(); router.register('livros',BookViewSet,basename='livros'); router.register('leituras',LibraryItemViewSet,basename='leituras'); router.register('sessoes-leitura',ReadingSessionViewSet,basename='sessoes-leitura'); router.register('metas',AnnualGoalViewSet,basename='metas')
urlpatterns=router.urls
