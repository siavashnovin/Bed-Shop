from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser):
    avatar = models.CharField(max_length=50 ,unique=True,verbose_name='نصویر آواتار',blank=True,null=True)
    email_active_code = models.CharField(max_length=100, unique=True,verbose_name='کد فعال سازی ایمیل',blank=True,null=True)

    class Meta:
        verbose_name='کاربر'
        verbose_name_plural='کاربران'

    def __str__(self):
        return self.get_full_name()
