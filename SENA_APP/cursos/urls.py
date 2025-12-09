from django.urls import path
from . import views

urlpatterns = [
    path('cursos/', views.lista_cursos, name='cursos'),
    path('cursos/detalles/<int:curso_id>', views.detalle_curso, name='detalles'),
  
]