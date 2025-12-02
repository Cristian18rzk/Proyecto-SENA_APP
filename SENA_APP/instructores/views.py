from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Instructor


# Create your views here.

def lista_instructores(request):
    lista_instructores = Instructor.objects.all().values()
    template = loader.get_template('all_instructores.html')
    
    context = {
        'lista_instructores': lista_instructores,
    }
    return HttpResponse(template.render(context, request))
  
  
def details_instructores(request, id):
  myinstructor = Instructor.objects.get(id=id)
  template = loader.get_template('details_instructores.html')
  context = {
    'myinstructor': myinstructor,
  }
  return HttpResponse(template.render(context, request))
  
def master(request):
  template = loader.get_template('master.html')
  return HttpResponse(template.render())
