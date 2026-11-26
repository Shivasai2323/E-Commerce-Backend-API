from django.urls import path
from . import views

urlpatterns=[
    path('home/',views.home),
    path('product/',views.product),
    path('product/<int:pk>/',views.productdetails),
]