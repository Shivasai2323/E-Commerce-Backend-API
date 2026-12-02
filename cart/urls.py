from django.urls import path
from . import views

urlpatterns=[
   path('cart/<int:pk>/',views.CartAPI.as_view()),
   path('cartdetails/<int:pk>/<int:id>/',views.cartdetailsAPI.as_view())
]