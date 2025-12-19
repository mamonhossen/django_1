from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return HttpResponse("alhamdulliah django is running")

def shop(request):
    return HttpResponse("welcome to alhamdulliah shop")
    

# Create your views here.
