from django.shortcuts import render
from django.http import HttpResponse

def ping(request):
    return HttpResponse("pong")

def home(request):
    return render(request, "home.html")
