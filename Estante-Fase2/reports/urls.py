from django.urls import path
from . import views
urlpatterns=[path('',views.report,name='report'),path('exportar-csv/',views.export_csv,name='export_csv')]
