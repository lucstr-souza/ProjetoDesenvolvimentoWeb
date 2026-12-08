from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
 ordering=('email',); list_display=('email','nome','is_staff','is_active'); fieldsets=UserAdmin.fieldsets+((None,{'fields':('nome','criado_em')}),)
