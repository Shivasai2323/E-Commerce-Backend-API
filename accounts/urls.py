from django.urls import path
from . import views
urlpatterns=[
    path('register/',views.registerAPI.as_view()),
    path('users/',views.userdetailsAPI.as_view()),
    path('login/',views.Loginuser)

]