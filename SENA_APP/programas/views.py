from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Programa


# Create your views here.

def lista_programas(request):
    lista_programas = Programa.objects.all().values()
    template = loader.get_template('lista_programas.html')
    
    context = {
        'lista_programas': lista_programas,
    }
    return HttpResponse(template.render(context, request))
  
  
def detalle_programas(request, id):
  myprograma = Programa.objects.get(id=id)
  template = loader.get_template('detalles_programas.html')
  context = {
    'myprograma': myprograma,
  }
  return HttpResponse(template.render(context, request))
  
def master(request):
  template = loader.get_template('master.html')
  return HttpResponse(template.render())
