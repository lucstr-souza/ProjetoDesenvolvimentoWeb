from django.contrib import admin
from .models import Book,LibraryItem,ReadingSession,AnnualGoal
admin.site.register(Book); admin.site.register(LibraryItem); admin.site.register(ReadingSession); admin.site.register(AnnualGoal)
