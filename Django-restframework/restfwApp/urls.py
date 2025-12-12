from django.urls import path
from .views import *
from restfwApp import views
urlpatterns=[
    # path('',home,name="home")
    path('', getData,),
    path('add/', addData),
    path('update/<int:pk>/', updateData),
    path('delete/<int:pk>/', deleteData),
    
]