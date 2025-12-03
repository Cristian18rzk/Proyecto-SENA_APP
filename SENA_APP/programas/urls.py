from django.urls import path
from . import views

urlpatterns = [
    path('', views.master, name='master'),
    path('programas/', views.lista_programas, name='programas'),
    path('programas/detalles/<int:id>', views.detalle_programas, name='detalles'),
  
]