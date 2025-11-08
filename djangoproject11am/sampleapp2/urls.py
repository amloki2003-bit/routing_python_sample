from django.urls import path
from sampleapp2 import views

urlpatterns=[
    path('',views.my_view),
]
