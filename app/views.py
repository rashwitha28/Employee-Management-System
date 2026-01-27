from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

from app.models import employee,holidays,news
from .forms import employeeform ,holidayform,newsform
import csv


# Create your views here.
def homeview(request):
    return render(request,"app/index.html")


@login_required

def infoview(request):
    return render(request,"app/info.html")


def empview(request):
    form=employeeform()
    if request.method =="POST":
        form = employeeform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/data/')
    return render(request,'app/employeeform.html',{'f':form})


def updateview(request, id):
    e=employee.objects.get(id=id)
    if request.method=='POST':
        form=employeeform(request.POST, instance=e)
        if form.is_valid():
            form.save()
            return redirect('/data/')
    return render(request,'app/update.html',{'emp':e})

def deleteview(request,id):
    e=employee.objects.get(id=id)
    e.delete()
    return redirect("/data/")

def dataview(request):
    data=employee.objects.all()
    return render (request,'app/data.html',{'d':data})
def downloadview(request):
    response=HttpResponse(content_type="text/csv")
    response['content-Disposition']='attachment;filename="employee1.csv"'
    employees=employee.objects.all()
    writer=csv.writer(response)
    writer.writerow(['emp name','emp id','designation','date of joining','department','salary package','experience'])
    for emp in employees:
        writer.writerow([emp.empname,emp.empid,emp.designation,emp.dateofjoining,emp.department,emp.salarypackage,emp.experience])
    return response
def holidayview(request):
    form=holidayform()
    if request.method =="POST":
        form = holidayform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/calender/')
    return render(request,'app/holiday.html',{'f':form})
def newsview(request):
    form=newsform()
    if request.method =="POST":
        form = newsform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/news1/')
    return render(request,'app/news.html',{'f':form})
def calenderview(request):
    data=holidays.objects.all()
    return render (request,'app/calender.html',{'d':data})
def news1view(request):
    data=news.objects.all()
    return render (request,'app/news1.html',{'d':data})
def emp1view(request):
    return render(request,'app/emp.html')