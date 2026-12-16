from django.db import models
from accounts.models import User
# Create your models here.
class products(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True,default=True)
    name=models.CharField(max_length=150)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    description=models.CharField(max_length=200,blank=True)
    created_at=models.DateField(auto_now_add=True)
    stock=models.IntegerField()

    def __str__(self):
        return self.name

