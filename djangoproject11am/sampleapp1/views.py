from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def v1(request):
    return HttpResponse("<h1>this is a v1 view from sampleapp</h1>");

def v2(request):
        return HttpResponse("<h1>this is a v2 view from sampleapp</h1>")


