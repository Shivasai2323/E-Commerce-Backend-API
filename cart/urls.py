from django.urls import path
from . import views

urlpatterns=[
   path('cart/',views.CartAPI.as_view()),
   path('cartdetails/<int:id>/',views.cartdetailsAPI.as_view())
]