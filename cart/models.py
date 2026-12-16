from django.db import models
from accounts.models import User 
from products.models import products
# Create your models here.
class Cart(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.user.username

class Cartitem(models.Model):
    cartid=models.ForeignKey(Cart,on_delete=models.CASCADE,related_name="items")
    productid=models.ForeignKey(products,on_delete=models.CASCADE)
    quantity=models.IntegerField()

    def __str__(self):
        return self.productid.name
    