from django.shortcuts import render

# Create your views here.
def home (request):
    return render (request,'home.html')

def  add(request):
    a= request.get['txtnum1']
    b= request.get['txtnum2']
    c=a+b
    return render(request,'result.html',{'c':c})
