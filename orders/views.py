from django.shortcuts import render
from rest_framework.views import APIView
from .models import Orders,OrderDetails
from .serializers import Orderserializer,Orderdetailserializer
from django.http import Http404
from rest_framework.response import Response
from rest_framework import status
from products.models import products
from cart.models import Cart,Cartitem
from rest_framework.decorators import permission_classes
from accounts.permissions import IsCustomer,IsSeller
from django.db import transaction
# Create your views here.
@permission_classes([IsCustomer])
class OrdersAPI(APIView):
    def get_object(self,request):
        try:
            return Orders.objects.filter(user_id=request.user).order_by('-id')
        except Orders.DoesNotExist:
            raise Http404
        
    def get(self,request):
        order=self.get_object(request)
        
        serializer=Orderserializer(order,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        try:
            with transaction.atomic():
                cart=Cart.objects.get(user=request.user)
        
                cartitems=cart.items.select_related("productid").all()

                if not cartitems:
                    return Response({"message":"no items found in cart"},status=status.HTTP_400_BAD_REQUEST)
                total=0
                for items in cartitems:
                    total+=items.productid.price*items.quantity

                order=Orders.objects.create(
                    user=request.user,
                    totalamount=total
                )

                for items in cartitems:

                    orderdetail=OrderDetails.objects.create(
                        orderid=order,
                        productid=items.productid,
                        quantity=items.quantity,
                        price=items.productid.price
                    )
                    items.productid.stock-=items.quantity
                    items.productid.save()
                cartitems.delete()
                serializer=Orderserializer(order)
                return Response(serializer.data,status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"Transaction Failed:",str(e)},status=status.HTTP_400_BAD_REQUEST)
    

