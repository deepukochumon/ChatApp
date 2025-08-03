from django.urls import path,include
from django.contrib.auth.views import LoginView,LogoutView
from . import views

urlpatterns=[
    path('',views.chat_room,name="chat_room"),
    path('accounts/',include('django.contrib.auth.urls')),

]