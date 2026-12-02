from django.shortcuts import render
from rest_framework.views import APIView
from .models import User
from .serializers import Userserializer
from rest_framework.response import Response
from rest_framework import status
# Create your views here.
class registerAPI(APIView):
    def post(self,request):
        serializer=Userserializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message":"User registered"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class userdetailsAPI(APIView):
    def get(self,request):
        user=User.objects.all()
        print(user)
        serializer=Userserializer(user,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
