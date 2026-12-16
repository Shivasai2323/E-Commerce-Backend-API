from rest_framework import serializers
from .models import User
class Userserializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["id","username","email","mobileno","password","role"]

    def create(self,validated_data):
        user=User.objects.create_user(**validated_data)
        return user

