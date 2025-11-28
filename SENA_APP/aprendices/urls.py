from django.urls import path
from . import views

urlpatterns = [
    path('', views.master, name='master'),
    path('aprendices/', views.aprendices, name='aprendices'),
    path('aprendices/details/<int:id>', views.aprendices, name='aprendices'),
  
]