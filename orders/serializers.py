from rest_framework import serializers
from .models import OrderDetails,Orders
from cart.models import Cartitem,Cart
class Orderdetailserializer(serializers.ModelSerializer):
    class Meta:
        model=OrderDetails
        fields="__all__"


class Orderserializer(serializers.ModelSerializer):
    orderdetails=Orderdetailserializer(many=True,read_only=True)
    class Meta:
        model=Orders
        fields=["id","orderdetails","totalamount"]

    