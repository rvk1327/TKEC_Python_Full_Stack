from django.shortcuts import render
from .models import *

# Create your views here.

def Homepage(request):
    return render(request,'index.html');

# https://localhost:8000/student/welcome

def Registerpage(request):
    if(request.method == 'POST'):
        rollno = request.POST.get('rno');
        sme = request.POST.get('stname');
        email = request.POST.get('emailid');
        strank = request.POST.get('rank');

        Student.objects.create(
            rno = rollno,
            stname = sme,
            emailid = email,
            rank = int(strank)
        )

    return render(request,'student_register.html');

def Studentdata(request):
    context = {
        'all_students':Student.objects.all
    }
    return render(request,'student_data.html',context);