from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# def response(request):
#     return HttpResponse('Hello World')

def response(request):
    return render(request, 'index.html', {'name': 'Django'})