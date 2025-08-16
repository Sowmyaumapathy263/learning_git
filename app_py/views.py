from django.shortcuts import render
from .models import Student
from django.http import HttpResponse


def InsertRecords(request):
    sno=input("Enter the student number: ")
    sname=input("Enter the student name: ")
    number=input("Enter the Phonrnumber:")
    address=input("Enter the address: ")

    std=Student()
    std.SNO=sno
    std.SNAME=sname
    std.ADDRESS=address
    std.SNUMBER=number
    std.save()
    return HttpResponse("Records inserted...!")

def ReadRecords(request):
    result=Student.objects.all()
    return render(request,'./index.html',context={'records':result}) 

def updatetemplates(request):
    return render (request,'index2.html')

def updaterecords(request):
    id=input("Enter the id")             
    mydata=Student.objects.get(id=id)
    mydata.SNO=input("enter student number")
    mydata.SNAME=input("enter name")
    mydata.NUMBER=input("enter number")
    mydata.ADDRESS=input("enter address")
    mydata.save()

    id=request.POST['id']    
    Sno=request.POST['sno']
    Sname=request.POST['sname']
    Snumber=request.Post['snumber']
    Address=request.POST['address']
    mydata=Student.objects.get(id=id)
    mydata.SNO=Sno
    mydata.SNAME=Sname
    mydata.SNUMBER=Snumber
    mydata.ADDRESS=Address
    mydata.save()
    return HttpResponse("records updated")

def deleterecords(request):
    name= input("enter the name:")
    mydata=Student.objects.get(SNAME=name)
    mydata.delete()
    mydata.save()
    return HttpResponse("records deleted")

