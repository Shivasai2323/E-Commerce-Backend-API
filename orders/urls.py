from django.urls import path
from . import views
urlpatterns=[
    path("orders/",views.OrdersAPI.as_view()),
]