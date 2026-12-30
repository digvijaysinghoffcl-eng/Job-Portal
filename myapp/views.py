from django.shortcuts import render

# Create your views here.
from django.shortcuts import redirect, render
from django.contrib.auth.hashers import  make_password
from .models import mst1, mstpost, mstform
from django.db import models
from django.shortcuts import render,redirect
#for logout
from django.contrib.auth import logout
#for call model
from . import models
from django.contrib import messages
from django.http import JsonResponse
from django.core.files.storage import FileSystemStorage
from django.db import IntegrityError, DatabaseError
from django.utils.dateparse import parse_date, parse_time
from decimal import Decimal, InvalidOperation
from datetime import timedelta
from django.utils import timezone

# Create your views here.

def base(request):
    return render(request, 'base.html')

def dash(request):
    return render(request, 'dash.html')

def index(request):
    res = ""

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        if mst1.objects.filter(email=email).exists():
            return redirect('dash')
        else:
            res = "This is invaild"

    return render(request, 'index.html', {'res': res})

def create(request):

    res = ""

    if request.method == "POST":

        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if mst1.objects.filter(email=email).exists():

            res = "Email already registered!"

        else:

            mst1.objects.create(
                name=name,
                phone=phone,
                email=email,
                password=make_password(password)
            )
            
            return redirect('index')

    return render(request, 'create.html', {'res': res})

    # return render(request, 'create.html')


# Display jobs from database
def job(request):
    jobs = mstpost.objects.all()
    return render(request, 'job.html',{'jobs': jobs})

def form(request):

    res=""

    if request.method =="POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        role = request.POST.get('role')

        if mstform.objects.filter(email=email).exists():
        
             res = "You Have Already Applied for This Job!"
        
        else:
        
            mstform.objects.create(
               name=name,
               phone=phone,
               email=email,
               role=role,
                        
            )
                    
        return redirect('user')

    return render(request, 'form.html')



def user(request):
    applicants = mstform.objects.all()
    return render(request, 'user.html',{'applicants': applicants})


def post(request):

    res = ""

    if request.method == "POST":

        title = request.POST.get('title')
        company = request.POST.get('company')
        location = request.POST.get('location')
        job_type = request.POST.get('job_type')
        experience = request.POST.get('experience')
        salary = request.POST.get('salary')
        skills = request.POST.get('skills')
        description = request.POST.get('description')
        deadline = request.POST.get('deadline')
        email = request.POST.get('email')

        if mstpost.objects.filter(title=title).exists():

            res = "This job has already been posted!"

        else:

            mstpost.objects.create(
                title=title,
                company=company,
                location=location,
                job_type=job_type,
                experience=experience,
                salary=salary,
                skills=skills,
                description=description,
                deadline=deadline,
                email=email
            )

            return redirect('job')

    return render(request, 'post.html', {'res': res})



def thanks(request):
    return render(request , 'thanks.html')