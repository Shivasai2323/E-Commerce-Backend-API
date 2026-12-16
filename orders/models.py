from django.db import models
from accounts.models import User
from products.models import products
# Create your models here.

class Orders(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    totalamount=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    created=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.user.username

class OrderDetails(models.Model):
    orderid=models.ForeignKey(Orders,on_delete=models.CASCADE,related_name="orderdetails")
    productid=models.ForeignKey(products,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    price=models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return self.productid.name

    

