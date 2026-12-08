from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models

class UserManager(BaseUserManager):
 use_in_migrations=True
 def _create_user(self,email,password,**extra):
  if not email: raise ValueError('Informe um e-mail.')
  email=self.normalize_email(email)
  user=self.model(email=email,username=email,**extra); user.set_password(password); user.save(using=self._db); return user
 def create_user(self,email,password=None,**extra):
  extra.setdefault('is_staff',False); extra.setdefault('is_superuser',False); return self._create_user(email,password,**extra)
 def create_superuser(self,email,password=None,**extra):
  extra.setdefault('is_staff',True); extra.setdefault('is_superuser',True); extra.setdefault('is_active',True)
  if extra.get('is_staff') is not True or extra.get('is_superuser') is not True: raise ValueError('Superusuário precisa de is_staff e is_superuser.')
  return self._create_user(email,password,**extra)

class User(AbstractUser):
 email=models.EmailField(unique=True)
 nome=models.CharField(max_length=150)
 username=models.CharField(max_length=150,unique=True,blank=True)
 criado_em=models.DateTimeField(auto_now_add=True)
 USERNAME_FIELD='email'; REQUIRED_FIELDS=['nome']
 objects=UserManager()
 def save(self,*args,**kwargs):
  if self.email: self.username=self.email
  super().save(*args,**kwargs)
 def __str__(self): return self.email
