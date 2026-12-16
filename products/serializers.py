from rest_framework import serializers
from .models import products

class prdSerializer(serializers.ModelSerializer):
    
    class Meta:
        model=products
        fields="__all__"
        read_only=['role']

class productpostSerializer(serializers.ModelSerializer):
    class Meta:
        model=products
        fields=['name','price','description','stock']

class productdisplaySerializer(serializers.ModelSerializer):
    sellername=serializers.CharField(source="user.username",read_only=True)
    class Meta:
        model=products
        fields=["id","name","price","description","stock","sellername"]
