from django.shortcuts import render

# Create your views here.
def my_view(request):
    return render(request,'index.html',{'name':'lokesh','age':23})


