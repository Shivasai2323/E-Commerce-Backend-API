from django.shortcuts import render
from django.http import HttpResponse
from .models import products
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import prdSerializer
# Create your views here.

def home(request):
    return HttpResponse('sdfghj')

@api_view(['GET','POST'])
def product(request):
    if request.method=='GET':
        prd=products.objects.all()
        serializer=prdSerializer(prd,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    elif request.method=='POST':
        serializer=prdSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET','PATCH','DELETE'])
def productdetails(request,pk):
    
    try:
        prd=products.objects.get(id=pk)
    except products.DoesNotExist():
        return Response(status=status.HTTP_400_BAD_REQUEST)

    if request.method=='GET':
        prd=products.objects.get(id=pk)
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
    