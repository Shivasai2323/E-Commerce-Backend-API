from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    Role_choices=(
        ('Seller','seller'),
        ('Customer','customer'),
    )
    username=models.CharField(max_length=150,unique=True)
    email=models.EmailField()
    mobileno=models.CharField(max_length=10)
    role=models.CharField(max_length=20,choices=Role_choices,default='Customer')


    def __str__(self):
        return self.username