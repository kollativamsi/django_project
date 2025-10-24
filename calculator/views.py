from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def addition(request):
    if request.method == 'GET':
        return render(request,'calculator/first.html')
    if request.method == 'POST':
        v1=int(request.POST['t1'])
        v2=int(request.POST['t2'])
    if 'add' in request.POST:
        result=v1+v2
        action='Addition'
    elif 'sub' in request.POST:
        result=v2-v1
        action='Substraction'
    elif 'div' in request.POST:
        result=v2//v1
        action='Division'
    else:
        result=v1*v2
        action='Multiplication'
    return render(request,'calculator/first.html',{'result':result,'action':action})
    
def table(request):
    if request.method == 'GET':
        return render(request,'calculator/mtable.html')
    if request.method == 'POST':
        output=[]
        n=int(request.POST['t1'])
        for i in range(1,11):
            s=str(n)+'*'+str(i)+'='+str(n*i)
            output.append(s)
        return render(request,'calculator/mtable.html',{'output':output})


