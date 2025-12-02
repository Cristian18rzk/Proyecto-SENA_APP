from django.urls import path
from . import views

urlpatterns = [
    path('', views.master, name='master'),
    path('instructores/', views.lista_instructores, name='instructores'),
    path('instructores/details/<int:id>', views.details_instructores, name='details'),
  
]