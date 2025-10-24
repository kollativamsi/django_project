from django.shortcuts import render
from django.http import HttpResponse 
# Create your views here.
def display(request):
    return HttpResponse("Hello wordl!, we are going to learn Django with in a month")