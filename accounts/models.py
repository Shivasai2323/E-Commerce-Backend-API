from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    username=models.CharField(max_length=150,unique=True)
    email=models.EmailField()
    mobileno=models.IntegerField()

    def __str__(self):
        return self.username