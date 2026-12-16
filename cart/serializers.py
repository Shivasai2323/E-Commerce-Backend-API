from rest_framework import serializers
from .models import Cart,Cartitem
from products.models import products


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
    
    productname=serializers.ReadOnlyField(source='productid.name')
    price=serializers.SerializerMethodField()
    class Meta:
        model=Cartitem
        fields=["id","productid","productname","price","quantity"]

    def get_price(self,obj):
        return obj.productid.price

class cartserializer(serializers.ModelSerializer):
    items=Cartitemsserializer(many=True,read_only=True)
    totalamount=serializers.SerializerMethodField()
    class Meta:
        model=Cart
        fields=["id","items","totalamount"]
        
    def get_totalamount(self,obj):
        return sum(item.productid.price*item.quantity
                   for item in obj.items.all())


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