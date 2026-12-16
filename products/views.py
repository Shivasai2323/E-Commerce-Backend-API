from django.shortcuts import render
from django.http import HttpResponse
from .models import products
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework import status
from accounts.permissions import IsCustomer,IsSeller
from rest_framework.permissions import IsAdminUser
from .serializers import prdSerializer,productpostSerializer,productdisplaySerializer
# Create your views here.

def home(request):
    return HttpResponse('sdfghj')

@api_view(['GET'])
@permission_classes([IsCustomer])
def displayproducts(request):
    if request.method=='GET':
        prd=products.objects.all()
        serializer=productdisplaySerializer(prd,many=True)
        print("data")
        return Response(serializer.data,status=status.HTTP_200_OK)
    
@api_view(['GET','POST'])
@permission_classes([IsSeller])
def product(request):
    if request.method=='GET':
        prd=products.objects.filter(user=request.user)
        serializer=prdSerializer(prd,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    elif request.method=='POST':
        serializer=productpostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET','PATCH','DELETE'])
@permission_classes([IsSeller])
def productdetails(request,pk):
    
    try:
        prd=products.objects.get(id=pk,user=request.user)
    except products.DoesNotExist():
        return Response(status=status.HTTP_400_BAD_REQUEST)

    if request.method=='GET':
        prd=products.objects.get(id=pk,user=request.user)
        serilaizer=prdSerializer(prd)
        return Response(serilaizer.data,status=status.HTTP_200_OK)
    
    elif request.method=='PATCH':
        prd=prdSerializer(prd,data=request.data,partial=True) 
        if prd.is_valid():
            prd.save()
            return Response(prd.data,status=status.HTTP_202_ACCEPTED)       
        return Response(prd.errors,status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method=='DELETE':
        prd.delete()
        return Response(status=status.HTTP_200_OK)




