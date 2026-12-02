from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import cartserializer,Cartitemserializer,Cartitemsserializer,cartdetailserializer
from .models import Cartitem,Cart
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
# Create your views here.

class CartAPI(APIView):
    def get_object(self,pk):
        try:
            return Cart.objects.get(user=pk)
        except Cart.DoesNotExist:
            raise Http404
        
    def get(self,request,pk):
        cart=self.get_object(pk)
        cartitems=Cartitem.objects.filter(cartid=cart)
        serializer=Cartitemsserializer(cartitems,many=True)

        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self,request,pk):

        cart,created=Cart.objects.get_or_create(user_id=pk)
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

class cartdetailsAPI(APIView):
    def get(self,request,pk,id):
        try:
            cart=Cart.objects.get(user_id=pk)
            item=Cartitem.objects.get(cartid=cart,id=id)
            serializer=Cartitemsserializer(item)
            return Response(serializer.data,status=status.HTTP_200_OK)
        except Cartitem.DoesNotExist:
            return Response("no item is found ",status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request,pk,id):
        try:
            cart=Cart.objects.get(user_id=pk)
            item=Cartitem.objects.get(cartid=cart,id=id)
            serializer=cartdetailserializer(item,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_200_OK)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        except Cartitem.DoesNotExist:
            return Response('no item is found',status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,pk,id):
        try:
            cart=Cart.objects.get(user_id=pk)
            item=Cartitem.objects.get(cartid=cart,id=id)
            item.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Cartitem.DoesNotExist:
            return Response("no item is found ",status=status.HTTP_400_BAD_REQUEST)
    
   