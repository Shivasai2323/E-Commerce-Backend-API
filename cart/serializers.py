from rest_framework import serializers
from .models import Cart,Cartitem
from products.models import products
class cartserializer(serializers.ModelSerializer):
    class Meta:
        model=Cart
        fields="__all__"

class Cartitemserializer(serializers.ModelSerializer):
    
    class Meta:
        model=Cartitem
        fields=["productid","quantity"]
    def validate(self,attrs):
        quantity=attrs.get("quantity")
        product=attrs.get("productid")
        
        if quantity<=0:
            raise serializers.ValidationError("Quantity must grater than zero")
        if product.stock<quantity:
            raise serializers.ValidationError(f"{product.stock} items available")
        return attrs

class Cartitemsserializer(serializers.ModelSerializer):
    cartname=serializers.ReadOnlyField(source='cartid.user.username')
    productname=serializers.ReadOnlyField(source='productid.name')

    
    class Meta:
        model=Cartitem
        fields=["id","cartname","productname","quantity"]

class cartdetailserializer(serializers.ModelSerializer):
    class Meta:
        model=Cartitem
        fields=["quantity"]

    def validate(self, attrs):
        product=self.instance.productid
        quantity=attrs.get('quantity')
        if quantity>product.stock:
            raise serializers.ValidationError(f"{product.stock} items available")
        if quantity<=0:
            raise serializers.ValidationError("Quantity must grater than zero")
        return attrs