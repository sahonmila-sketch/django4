from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("qalay.")

def index2(request):
    return HttpResponse("qalya.")

def index3(request):
    return HttpResponse("Qalay.")

# Create your views here.
