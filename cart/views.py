from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import cartserializer,Cartitemserializer,Cartitemsserializer,cartdetailserializer
from .models import Cartitem,Cart
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from rest_framework.decorators import permission_classes
from accounts.permissions import IsSeller,IsCustomer
# Create your views here.

@permission_classes([IsCustomer])
class CartAPI(APIView):
    def get_object(self,request):
        try:
            cart,created=Cart.objects.get_or_create(user=request.user)
            return cart
        except Cart.DoesNotExist:
            raise Http404
        
    def get(self,request):
        cart=self.get_object(request)
        serializer=cartserializer(cart)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self,request):
        cart,created=Cart.objects.get_or_create(user=request.user)
        print(cart)
        serializer=Cartitemserializer(data=request.data)

        if serializer.is_valid():
            product=serializer.validated_data['productid']
            items=Cartitem.objects.filter(cartid=cart,productid=product).first()
            print(product,items)
            if items:
                items.quantity=serializer.validated_data['quantity']
                items.save()
            else:
                Cartitem.objects.create(
                    cartid=cart,
                    productid=serializer.validated_data['productid'],
                    quantity=serializer.validated_data['quantity']
                )
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors)

@permission_classes([IsCustomer])
class cartdetailsAPI(APIView):
    def get(self,request,id):
        try:
            cart=Cart.objects.get(user_id=request.user)
            item=Cartitem.objects.get(cartid=cart,id=id)
            serializer=Cartitemsserializer(item)
            return Response(serializer.data,status=status.HTTP_200_OK)
        except Cartitem.DoesNotExist:
            return Response("no item is found ",status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request,id):
        try:
            cart=Cart.objects.get(user_id=request.user)
            item=Cartitem.objects.get(cartid=cart,id=id)
            serializer=cartdetailserializer(item,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_200_OK)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        except Cartitem.DoesNotExist:
            return Response('no item is found',status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,id):
        try:
            cart=Cart.objects.get(user_id=request.user)
            item=Cartitem.objects.get(cartid=cart,id=id)
            item.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Cartitem.DoesNotExist:
            return Response("no item is found ",status=status.HTTP_400_BAD_REQUEST)
    
   