from django.shortcuts import render
from django.http import HttpResponse
from.models import Employee
# Create your views here.
def dbprocessing(request):
    return HttpResponse('DBApp got Response')

def insertemployee(request):
    if request.method == 'GET':
        return render(request,'DBApp/insert.html')
    
    if request.method == 'POST':
        eno = request.POST['eno']
        ename = request.POST['ename']
        esal = request.POST['esal']
        eobj = Employee.objects.create(empno=eno,empname=ename,salary=esal)
    return render(request, 'DBApp/insert.html',{'obj':eobj})

def selectemployee(request):
    if request.method == 'GET':
        emps = Employee.objects.all()
    return render(request,'DBApp/select.html',{'employees':emps})