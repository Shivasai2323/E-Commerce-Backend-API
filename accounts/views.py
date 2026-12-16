from django.shortcuts import render
from rest_framework.views import APIView
from .models import User
from .serializers import Userserializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view,permission_classes
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated,AllowAny
# Create your views here.

class registerAPI(APIView):
    permission_classes=[AllowAny]
    def post(self,request):
        serializer=Userserializer(data=request.data)
        role=request.data.get('role')
        if role not in ['Seller','Customer']:
            return Response({"message":"Invalid role"},status=status.HTTP_400_BAD_REQUEST)
        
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


@api_view(['POST'])
@permission_classes([AllowAny])
def Loginuser(request):
    if request.method=='POST':
        username=request.data.get("username")
        email=request.data.get("email")
        password=request.data.get("password")

        if not username or not email or not password:
            return Response({"Email, username password required "},
                            status=status.HTTP_400_BAD_REQUEST)
        user=User.objects.get(username=username,email=email)

        if not user.check_password(password):
            return Response({"password not valid"},status=status.HTTP_400_BAD_REQUEST)

        refresh=RefreshToken.for_user(user)

        return Response({
            "message":"Login successful",
            "tokens":{"refresh":str(refresh),"access token":str(refresh.access_token)}
        })
        