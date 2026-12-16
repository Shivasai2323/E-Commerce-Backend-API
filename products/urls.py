from django.urls import path
from . import views

urlpatterns=[
    path('home/',views.home),
    path('product/',views.product),
    path('display/',views.displayproducts),
    path('product/<int:pk>/',views.productdetails),
]